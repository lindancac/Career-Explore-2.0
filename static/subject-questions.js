/* Career field controls the questionnaire.
   Users confirm their selection before continuing. */

(() => {
  const data = document.getElementById('subject-fields');
  const subject = document.getElementById('subject');
  const education = document.getElementById('education');
  const continueButton = document.getElementById('continue-button');
  const recommendButton = document.getElementById('recommend-button');
  const note = document.getElementById('subject-question-note');

  if (!data || !subject || !education ||
      !continueButton || !recommendButton || !note) return;

  const mapping = JSON.parse(data.textContent);

  const rows = Array.from(
    document.querySelectorAll('[data-question]')
  );

  const groups = Array.from(
    document.querySelectorAll('[data-question-group]')
  );

  // Preserve the questionnaire when returning to edit answers.
  let confirmed = Boolean(
    education.value &&
    subject.value &&
    rows.some(row => !row.hidden)
  );

  function update() {
    const keys = new Set(mapping[subject.value] || []);

    const canContinue = Boolean(
      education.value && subject.value && keys.size > 0
    );

    const showQuestions = confirmed && canContinue;

    rows.forEach(row => {
      const visible = showQuestions && keys.has(row.dataset.question);

      row.hidden = !visible;

      const select = row.querySelector('select');
      select.disabled = !visible;
      select.required = visible;

      const trigger = row.querySelector('.select-trigger');

      if (trigger) {
        trigger.setAttribute('aria-required', String(visible));
      }
    });

    groups.forEach(group => {
      group.hidden = !Array.from(
        group.querySelectorAll('[data-question]')
      ).some(row => !row.hidden);
    });

    continueButton.hidden = showQuestions;
    continueButton.disabled = !canContinue;

    recommendButton.hidden = !showQuestions;
    recommendButton.disabled = !showQuestions;

    if (!education.value || !subject.value) {
      note.textContent =
        'Choose your education level and career field to continue.';
    } else if (keys.size === 0) {
      note.textContent =
        `No dedicated career profiles are available for ${subject.value} yet. Choose a supported field; unrelated careers will not be substituted.`;
    } else if (!confirmed) {
      note.textContent =
        'Click Continue to skills to load your questionnaire.';
    } else {
      note.textContent =
        `Showing only skills and interests used by careers in ${subject.value}. Results are limited to this field. Your existing selections are kept while you explore this form.`;
    }
  }

  function resetConfirmation() {
    confirmed = false;
    update();
  }

  education.addEventListener('change', resetConfirmation);
  subject.addEventListener('change', resetConfirmation);

  continueButton.addEventListener('click', () => {
    confirmed = true;
    update();

    const firstGroup = groups.find(group => !group.hidden);

    if (firstGroup) {
      firstGroup.setAttribute('tabindex', '-1');
      firstGroup.focus();
    }
  });

  update();
})();