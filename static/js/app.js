document.querySelectorAll('form').forEach((form) => {
  form.addEventListener('submit', () => {
    const btn = form.querySelector('button[type="submit"]');
    if (btn) {
      btn.disabled = true;
      const current = btn.innerText;
      btn.dataset.originalText = current;
      btn.innerText = 'Traitement...';
      setTimeout(() => {
        btn.disabled = false;
        btn.innerText = btn.dataset.originalText || current;
      }, 1500);
    }
  });
});
