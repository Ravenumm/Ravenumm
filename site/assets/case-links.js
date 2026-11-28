(() => {
  const openCase = () => {
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch (_) { return; }
    if (!id.startsWith('case-')) return;
    const target = document.getElementById(id);
    if (target instanceof HTMLDetailsElement) {
      target.open = true;
      target.scrollIntoView({block: 'start'});
    }
  };
  window.addEventListener('hashchange', openCase);
  openCase();
})();
