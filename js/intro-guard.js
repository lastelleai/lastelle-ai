(function () {
  var forceReplay = false;
  var skip = false;

  try {
    if (window.sessionStorage) {
      if (window.sessionStorage.getItem('lastelle_intro_force') === '1') {
        forceReplay = true;
        window.sessionStorage.removeItem('lastelle_intro_force');
      } else if (window.sessionStorage.getItem('lastelle_intro_seen') === '1') {
        skip = true;
      }
    }
  } catch (e) {}

  if (!forceReplay && !skip && document.referrer) {
    try {
      var ref = new URL(document.referrer);
      if (ref.origin === window.location.origin) {
        skip = true;
      }
    } catch (e) {}
  }

  if (skip) {
    window.__lastelleSkipIntro = true;
    document.documentElement.classList.remove('is-entering');
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', '#F2F2F0');
    try {
      if (window.sessionStorage) window.sessionStorage.setItem('lastelle_intro_seen', '1');
    } catch (e) {}
  }
})();
