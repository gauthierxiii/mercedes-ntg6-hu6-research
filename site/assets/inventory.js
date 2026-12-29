// SPDX-License-Identifier: MIT
(() => {
  const panel = document.querySelector('#inventory .file-list');
  const query = panel.querySelector('#fileQuery');
  const type = panel.querySelector('#fileType');
  const count = panel.querySelector('#matchCount');
  const entries = Array.from(panel.querySelectorAll('tbody tr'), row => {
    const file = row.cells[1].textContent.toLowerCase();
    const kind = file.endsWith('.py') ? 'py' : /\.(json|gz)$/.test(file) ? 'data' : 'md';
    return {row, kind, text: file + ' ' + row.cells[2].textContent.toLowerCase()};
  });
  function filter() {
    const term = query.value.trim().toLowerCase();
    let matches = 0;
    for (const {row, kind, text} of entries) {
      row.hidden = (type.value !== '' && type.value !== kind) || !text.includes(term);
      if (!row.hidden) matches++;
    }
    count.textContent = matches ? matches + ' of ' + entries.length + ' files' : 'No matches. Try another name or reset.';
  }
  query.addEventListener('input', filter);
  type.addEventListener('change', filter);
  panel.querySelector('#clearFilter').onclick = () => {
    query.value = type.value = '';
    filter();
    query.focus();
  };
  panel.querySelector('.inventory-tools').hidden = false;
  filter();
})();
