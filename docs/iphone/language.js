(() => {
  const links = document.querySelectorAll('.web-lang a');
  for (const link of links) link.addEventListener('click', () => {
    try { localStorage.setItem('aura-web-language', link.dataset.language || document.documentElement.lang); } catch {}
  });
})();
