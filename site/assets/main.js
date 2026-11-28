(() => {
  const revealCase = () => {
    const target = document.getElementById(window.location.hash.slice(1));
    if (target && target.tagName === 'DETAILS') target.open = true;
  };
  revealCase();
  window.addEventListener('hashchange', revealCase);
  const menu = document.querySelector('.menu-toggle');
  const nav = document.querySelector('#navigation');
  const closeMenu = () => { menu.setAttribute('aria-expanded', 'false'); nav.classList.remove('is-open'); };
  menu.addEventListener('click', () => {
    const open = menu.getAttribute('aria-expanded') !== 'true';
    menu.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('is-open', open);
  });
  nav.querySelectorAll('a').forEach(a => a.addEventListener('click', closeMenu));
  document.addEventListener('keydown', event => { if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') { closeMenu(); menu.focus(); } });
  document.addEventListener('click', event => { if (!event.target.closest('.site-header')) closeMenu(); });
  document.querySelector('[data-language]').addEventListener('click', function () {
    const href = this.getAttribute('href').split('#')[0];
    this.setAttribute('href', href + window.location.hash);
  });
  const button = document.querySelector('.copy-email');
  button.addEventListener('click', async () => {
    const status = document.querySelector('#copy-status');
    try {
      if (navigator.clipboard && window.isSecureContext) await navigator.clipboard.writeText(button.dataset.email);
      else {
        const field = document.createElement('textarea'); field.value = button.dataset.email;
        field.style.position = 'fixed'; field.style.opacity = '0'; document.body.appendChild(field);
        field.select(); const copied = document.execCommand('copy'); field.remove(); button.focus();
        if (!copied) throw new Error('Copy unavailable');
      }
      status.textContent = button.dataset.success;
    } catch { status.textContent = button.dataset.error; }
  });
})();
