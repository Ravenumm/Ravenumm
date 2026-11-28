(() => {
  const control = document.getElementById('theme');
  const allowed = ['system', 'light', 'dark'];
  let saved = 'system';
  try { saved = localStorage.getItem('portfolio-theme') || 'system'; } catch (_) {}
  if (!allowed.includes(saved)) saved = 'system';
  const apply = value => {
    if (value === 'system') delete document.documentElement.dataset.theme;
    else document.documentElement.dataset.theme = value;
  };
  apply(saved);
  if (control) {
    control.value = saved;
    control.addEventListener('change', () => {
      apply(control.value);
      try { localStorage.setItem('portfolio-theme', control.value); } catch (_) {}
    });
    document.getElementById('theme-control').hidden = false;
  }
})();
