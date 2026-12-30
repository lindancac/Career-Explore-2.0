/* Career field controls all three sections. Answers stay in the current form. */
(() => {
  const data = document.getElementById('subject-fields');
  const subject = document.getElementById('subject');
  if (!data || !subject) return;
  const mapping = JSON.parse(data.textContent);
  function update() {
    const keys = new Set(mapping[subject.value] || []);
    document.querySelectorAll('[data-question]').forEach(row => {
      const visible = keys.has(row.dataset.question);
      row.hidden = !visible;
      const select = row.querySelector('select');
      select.disabled = !visible;
      select.required = visible;
      const trigger = row.querySelector('.select-trigger');
      if (trigger) trigger.setAttribute('aria-required', String(visible));
    });
    document.querySelectorAll('[data-question-group]').forEach(group => {
      group.hidden = !Array.from(group.querySelectorAll('[data-question]')).some(row => !row.hidden);
    });
    const recommendButton = document.getElementById('recommend-button');
recommendButton.disabled = keys.size === 0;
    document.getElementById('subject-question-note').textContent = !subject.value
      ? 'Choose a career field to load its skills and interests.'
      : keys.size
        ? `Showing only skills and interests used by careers in ${subject.value}. Results are limited to this field. Your existing selections are kept while you explore this form.`
        : `No dedicated career profiles are available for ${subject.value} yet. Choose a supported field; unrelated careers will not be substituted.`;
  }
  subject.addEventListener('change', update);
  update();
})();
