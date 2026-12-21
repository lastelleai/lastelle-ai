# LST-N-002: Per-Layer Embedding ({PLE}) Memory Accounting on 8 {GiB}-Class Unified-Memory Edge Silicon

- **Document ID:** `LST-N-002`
- **Version:** `1.0.0`
- **DOI:** [`10.5281/zenodo.25487727`](https://doi.org/10.5281/zenodo.25487727)
- **Category:** Edge AI Systems & Memory Architecture
- **Published:** December 20, 2026
- **Author:** Damien Rosecraft (Lastelle AI)

## Abstract
Modern edge-optimized transformer families such as Google's `Gemma 4` E-series introduce **Per-Layer Embeddings (PLE)** to expand representation capacity without increasing active matrix-multiplication FLOPs [1]. Because PLE parameters are indexed via lookup rather than dense GEMM, model names advertise *effective* active-compute parameter counts (`E2B` for $2.3\text{B}$ effective; `E4B` for $4.5\text{B}$ effective) rather than total resident parameters ($\approx 5.1\text{B}$ and $\approx 8.0\text{B}$, respectively) [1]. While this distinction accurately characterizes decode arithmetic intensity on discrete-VRAM hosts where lookup tables can be offloaded to abundant host DRAM [3], it creates a severe sizing trap on **8 GiB Unified Memory Architecture (UMA) edge SoCs**. On UMA hardware, CPU RAM and GPU/NPU memory share the exact same physical DRAM pool — meaning "CPU offload" of PLE tables reclaims zero physical bytes. This note derives exact PLE parameter and memory budget equations from published `Gemma 4` specifications [1, 2], contrasts per-row INT8 ($1.0078\text{ B/p}$) against GGUF `Q8_0` ($1.0625\text{ B/p}$) and main-embedding precision overhead, analyzes how tensor layout (`[L, V, d_PLE]` vs. `[V, L, d_PLE]`) changes demand-paged NVMe IOPS by an order of magnitude, and illustrates an explicit admission budget for 8 GiB multi-service edge nodes.

## 1. The Effective-vs.-Resident Parameter Split
In a standard decoder-only transformer with vocabulary size $V$ and model dimension $d_{\text{model}}$, token embeddings occupy a single $V \times d_{\text{model}}$ matrix (often weight-tied to the LM head).

In architectures utilizing **Per-Layer Embeddings (PLE)** — such as `Gemma 4 E2B` and `E4B` [1, 2] — every decoder layer $\ell \in \{1, \dots, L\}$ maintains its own dedicated token-lookup slice of dimension $V \times d_{\text{PLE}}$ (`hidden_size_per_layer_input = 256` across a $V = 262{,}144$ multilingual/multimodal vocabulary). For each token ID, layer $\ell$ performs an $O(1)$ table gather of a $d_{\text{PLE}}$-dimensional vector, projects and normalizes it, and injects it as a layer-specific residual conditioning signal. From a Roofline perspective [3], PLE lookups contribute negligible FLOPs while dramatically raising static memory residency.

The exact number of static parameters locked exclusively in PLE lookup tables is:
$$N_{\text{PLE}} = L \cdot V \cdot d_{\text{PLE}}$$

Evaluating this exact identity for the published `Gemma 4` edge configurations ($V = 262{,}144$, $d_{\text{PLE}} = 256$) [1]:

| Model Variant | Layers ($L$) | Effective Params | Published Total Params | Exact $N_{\text{PLE}} = L \cdot V \cdot d_{\text{PLE}}$ | PLE Share of Total |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`Gemma 4 E2B`** | $35$ | $2.3\text{B}$ | $\approx 5.1\text{B}$ | $2,348,810,240$ ($2.349\text{B}$) | **$46.1\%$** |
| **`Gemma 4 E4B`** | $42$ | $4.5\text{B}$ | $\approx 8.0\text{B}$ | $2,818,572,288$ ($2.819\text{B}$) | **$35.2\%$** |

*Note:* The remaining difference between total parameters and effective + PLE parameters accounts for standard input/output vocabulary embeddings ($V \times d_{\text{model}}$) and multimodal encoder projections. Because published headline totals (`5.1B`, `8.0B`) carry two significant figures ($\pm 0.05\text{B}$ rounding), derived total weight budgets carry an inherent $\pm 0.03\text{–}0.05\text{ GiB}$ uncertainty unless computed directly from exact checkpoint tensor shapes.

## 2. Memory Accounting Model on Unified-Memory Edge Hardware
Let $M_{\text{phys}}$ denote total physical DRAM on an embedded UMA module (e.g., $M_{\text{phys}} = 8.00\text{ GiB}$, with usable OS-visible RAM typically $M_{\text{usable}} \approx 7.4\text{–}7.6\text{ GiB}$ after firmware/carveout reservations).

The steady-state resident memory footprint of an edge inference node is:
$$M_{\text{total}} = M_{\text{OS}} + M_{\text{runtime}} + M_{\text{weights}} + M_{\text{KV}}(S) + M_{\text{act}} + M_{\text{aux}}$$
where $M_{\text{OS}}$ is the kernel and system daemons, $M_{\text{runtime}}$ is the CUDA/Vulkan/NPU execution context and allocator arena, $M_{\text{weights}}$ is resident model weight memory, $M_{\text{KV}}(S)$ is KV-cache allocation at context length $S$ (reduced on Gemma 4 E-series by cross-layer KV sharing [1]), $M_{\text{act}}$ is peak prefill activation scratch memory, and $M_{\text{aux}}$ is any co-resident edge workload (e.g., local speech/audio inference or telemetry buffers).

### 2.1 Why "CPU Offload" Fails on UMA Silicon & NVMe Tensor-Layout Impact
On a discrete-GPU workstation (e.g., $8\text{ GiB}$ VRAM + $32\text{ GiB}$ host DDR5), placing $N_{\text{PLE}}$ in pinned host memory removes $N_{\text{PLE}} \cdot b_{\text{PLE}}$ bytes from VRAM at the cost of a small per-token PCIe gather: exactly $L \cdot d_{\text{PLE}} \cdot b_{\text{PLE}} = 8.75\text{ KiB}$ (INT8) / $17.50\text{ KiB}$ (BF16) per token for `E2B` ($L = 35$), and $10.50\text{ KiB}$ (INT8) / $21.00\text{ KiB}$ (BF16) per token for `E4B` ($L = 42$).

On a **Unified Memory Architecture (UMA)** edge SoC, however, CPU and GPU address the exact same physical LPDDR pool:
$$M_{\text{DRAM,UMA}} = M_{\text{CPU}} + M_{\text{GPU}} \le M_{\text{usable}}$$
Moving PLE tables from GPU memory to CPU memory shifts the accounting label without reducing $M_{\text{DRAM,UMA}}$ by a single byte. The only true escape from DRAM residency is `mmap`-backed demand paging from NVMe flash, whose random-I/O cost depends critically on **tensor storage layout**:
- **Layer-major layout `[L, V, d_PLE]`:** Each layer's $256$-element row ($256\text{–}512\text{ B}$) resides in a separate $67\text{–}134\text{ MiB}$ table. An uncached token lookup triggers **$35\text{–}42$ disjoint random $4\text{ KiB}$ page faults** per token ($140\text{–}168\text{ KiB}$ read amplification and severe tail latency).
- **Token-major layout `[V, L, d_PLE]`** (as used in fused `embed_tokens_per_layer` storage [2]): All $L$ layer vectors for one token ID sit in **one contiguous $8.75\text{–}10.50\text{ KiB}$ row** (INT8) — only **3 contiguous $4\text{ KiB}$ pages** ($1$ coalesced NVMe read per uncached token, reducing random IOPS by $> 10\times$, though still vulnerable to flash wear and $50\text{–}200\,\mu\text{s}$ miss spikes under tight page-cache pressure).

### 2.2 Quantization Weight Footprint Comparison (Per-Row INT8 vs. GGUF `Q8_0`)
Using standard block-quantized byte-per-parameter factors:
- $b_{\text{Q4}} \approx 0.5625\text{ B/param}$ (`Q4_K_M`-class 4-bit block quantization including group scales/zero-points),
- $b_{\text{INT8,row}} = (256 + 2)/256 = 1.0078\text{ B/param}$ (per-row INT8 with one FP16 scale per 256-dim PLE vector; $1.000\text{ B/param}$ idealized without scales),
- $b_{\text{Q8\_0}} = 34/32 = 1.0625\text{ B/param}$ (GGUF `Q8_0`, adding a 2-byte FP16 scale per 32-weight block — $+6.25\%$ overhead),
- $b_{\text{BF16}} = 2.0000\text{ B/param}$.

$$M_{\text{weights}} = \frac{(N_{\text{total}} - N_{\text{PLE}}) \cdot b_{\text{core}} + N_{\text{PLE}} \cdot b_{\text{PLE}}}{2^{30}}\;\text{[GiB]}$$

| Model Variant | Uniform Q4 ($0.5625\text{ B/p}$) | Q4 Core + Per-Row INT8 PLE ($1.0078\text{ B/p}$) | Q4 Core + GGUF `Q8_0` PLE ($1.0625\text{ B/p}$) | Full BF16 ($2.0\text{ B/p}$) |
| :--- | :--- | :--- | :--- | :--- |
| **`Gemma 4 E2B` ($\approx 5.1\text{B}$)** | $2.67\text{ GiB}$ | $3.65\text{ GiB}$ | $3.77\text{ GiB}$ | $9.50\text{ GiB}$ |
| **`Gemma 4 E4B` ($\approx 8.0\text{B}$)** | $4.19\text{ GiB}$ | $5.36\text{ GiB}$ | $5.50\text{ GiB}$ | $14.90\text{ GiB}$ |

*Additional main-embedding overhead:* Production `Q4_K_M` GGUF conversions also commonly retain the primary token embedding matrix ($V \times d_{\text{model}}$, $\approx 0.40\text{B}$–$0.67\text{B}$ parameters) at `Q8_0` or `Q6_K` rather than 4-bit, adding another **$+0.19\text{–}0.31\text{ GiB}$** on top of the table above (pushing realistic `E4B` mixed weights toward $\sim 5.8\text{ GiB}$). Retaining 8-bit precision on PLE tables is common because 4-bit PLE quantization degrades perplexity more sharply than 4-bit dense MLP quantization unless quantization-aware training (QAT) is used.

## 3. Illustrative Admission Scenario for an 8 GiB UMA Node
To illustrate the operational impact, consider a **parameterized representative scenario** (illustrative engineering budget, not measured device telemetry) on an 8 GiB UMA module ($M_{\text{usable}} = 7.50\text{ GiB}$) with $M_{\text{OS}} + M_{\text{runtime}} = 1.40\text{ GiB}$, KV-cache + prefill activation reserve $M_{\text{KV}} + M_{\text{act}} = 0.60\text{ GiB}$, and co-resident auxiliary services $M_{\text{aux}} = 1.00\text{ GiB}$:
$$M_{\text{budget}} = 7.50 - (1.40 + 0.60 + 1.00) = 4.50\text{ GiB}$$

Comparing against the weight footprints above ($\pm 0.05\text{ GiB}$ uncertainty from rounded total parameter counts):
- **Naive "effective parameter" estimate for `E4B` ($4.5\text{B} \times 0.5625 / 2^{30}$):** Predicts $2.36\text{ GiB}$ — falsely projecting $> 2.1\text{ GiB}$ of spare headroom.
- **Actual `E4B` resident footprint (Q4 core + `Q8_0` PLE):** Requires **$5.50\text{ GiB}$** ($5.36\text{ GiB}$ per-row INT8; up to $\sim 5.82\text{ GiB}$ if main embeddings stay `Q8_0`) — exceeding $M_{\text{budget}}$ by **$\ge 0.86\text{–}1.00\text{ GiB}$**, triggering OOM kills or swap thrashing under live multi-service load (even uniform Q4 at $4.19\text{ GiB}$ leaves only $\approx 0.31\text{ GiB}$ before prefill spikes).
- **Actual `E2B` resident footprint:** Requires $2.67\text{ GiB}$ (uniform Q4) to $3.77\text{ GiB}$ (Q4 core + `Q8_0` PLE), leaving **$\approx 0.73\text{–}1.83\text{ GiB}$** of deterministic operational headroom on an 8 GiB UMA module without upgrading to a 16 GiB SoM class.

## 4. Failure Modes & Qualification Checklist
Before locking an edge hardware BOM around any PLE-based or sparse-embedding model:
1. **Always size UMA DRAM from exact checkpoint `total_parameters`, never `effective_parameters`.** Effective parameters govern Roofline compute latency [3]; total resident parameters govern physical UMA occupancy.
2. **Audit exact per-tensor dtypes and block-scale overhead.** Inspect actual GGUF/TensorRT/MLX tensor dtypes (`embed_tokens_per_layer`, `per_layer_model_projection`, and primary `token_embd` [2]) rather than assuming a single global bits-per-weight scalar.
3. **Verify tensor layout before relying on `mmap`.** Confirm token-major `[V, L, d_PLE]` layout if demand-paging is considered, and never count evictable page cache as free RAM on latency-critical interactive nodes without measuring `mlock`/RSS under sustained peak prefill with swap disabled.

## References
1. Google DeepMind (2026). *Gemma 4 Model Architecture & Technical Specifications* (E2B 35-layer / E4B 42-layer Per-Layer Embeddings, `hidden_size_per_layer_input = 256`, 262,144 vocabulary, cross-layer KV sharing).
2. Hugging Face `transformers` Gemma 4 Configuration & Modeling Reference (`embed_tokens_per_layer`, `per_layer_model_projection`).
3. Williams, S., Waterman, A., & Patterson, D. (2009). Roofline: An insightful visual performance model for multicore architectures. *Communications of the ACM*, 52(4), 65–76.

### Citation
```bibtex
@techreport{rosecraft2026_lstn002,
  title       = {Per-Layer Embedding ({PLE}) Memory Accounting on 8 {GiB}-Class Unified-Memory Edge Silicon},
  author      = {Rosecraft, Damien},
  institution = {Lastelle AI},
  number      = {LST-N-002},
  version     = {1.0.0},
  year        = {2026},
  month       = dec,
  doi         = {10.5281/zenodo.25487727},
  url         = {https://lastelle.ai/research/ple-edge-memory-accounting/}
}
```
