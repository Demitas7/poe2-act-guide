for (const section of document.querySelectorAll('.checklist')) {
  const inputs = [...section.querySelectorAll('[data-reward]')];
  const storageKey = input => 'poe2-act-guide:0.5.5:' + input.dataset.reward;
  const refreshCount = () => {
    section.querySelector('output').textContent =
      '取得済み ' + inputs.filter(input => input.checked).length + ' / ' + inputs.length;
  };
  const reportStorageError = () => {
    section.querySelector('.storage-note').textContent = 'この環境では保存できません';
  };
  for (const input of inputs) {
    try {
      input.checked = localStorage.getItem(storageKey(input)) === '1';
    } catch {
      reportStorageError();
    }
    input.addEventListener('change', () => {
      try {
        if (input.checked) localStorage.setItem(storageKey(input), '1');
        else localStorage.removeItem(storageKey(input));
      } catch {
        reportStorageError();
      }
      refreshCount();
    });
  }
  refreshCount();
}
