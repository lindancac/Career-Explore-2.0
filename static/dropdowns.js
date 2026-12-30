/* Enhance native selects; the original controls still submit the form. */
(() => {
  const closeOthers = new Set();
  document.querySelectorAll('select').forEach(select => {
    const wrapper = document.createElement('div');
    wrapper.className = 'custom-select';
    select.before(wrapper);
    wrapper.append(select);
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'select-trigger';
    button.id = `${select.id}-trigger`;
    button.setAttribute('role', 'combobox');
    button.setAttribute('aria-haspopup', 'listbox');
    button.setAttribute('aria-expanded', 'false');
    button.setAttribute('aria-controls', `${select.id}-options`);
    button.setAttribute('aria-required', String(select.required));
    const label = document.querySelector(`label[for="${select.id}"]`);
    if (label) {
      label.id = `${select.id}-label`;
      label.htmlFor = button.id;
      button.setAttribute('aria-labelledby', `${label.id} ${button.id}`);
    }
    if (select.hasAttribute('aria-describedby')) button.setAttribute('aria-describedby', select.getAttribute('aria-describedby'));
    const text = document.createElement('span');
    const arrow = document.createElement('span');
    arrow.className = 'select-arrow';
    arrow.textContent = '▾';
    arrow.setAttribute('aria-hidden', 'true');
    button.append(text, arrow);
    const list = document.createElement('ul');
    list.id = `${select.id}-options`;
    list.className = 'select-options';
    list.setAttribute('role', 'listbox');
    if (label) list.setAttribute('aria-labelledby', label.id);
    list.hidden = true;
    let active = Math.max(select.selectedIndex, 0);
    const options = Array.from(select.options).map((option, index) => {
      const row = document.createElement('li');
      row.id = `${select.id}-option-${index}`;
      row.setAttribute('role', 'option');
      const caption = document.createElement('span');
      caption.textContent = option.textContent;
      const tick = document.createElement('span');
      tick.textContent = '✓';
      tick.className = 'select-check';
      tick.setAttribute('aria-hidden', 'true');
      row.append(caption, tick);
      row.addEventListener('mousedown', event => event.preventDefault());
      row.addEventListener('click', () => choose(index));
      list.append(row);
      return row;
    });
    function sync() {
      text.textContent = select.selectedOptions[0]?.textContent || 'Select an option';
      options.forEach((row, i) => row.setAttribute('aria-selected', String(i === select.selectedIndex)));
      button.classList.toggle('placeholder', !select.value);
    }
    function highlight(index) {
      active = Math.max(0, Math.min(options.length - 1, index));
      options.forEach((row, i) => row.classList.toggle('active', i === active));
      button.setAttribute('aria-activedescendant', options[active].id);
      options[active].scrollIntoView({block:'nearest'});
    }
    function close() {
      list.hidden = true;
      button.setAttribute('aria-expanded', 'false');
      button.removeAttribute('aria-activedescendant');
      wrapper.classList.remove('is-open');
    }
    function open() {
      closeOthers.forEach(fn => fn());
      list.hidden = false;
      wrapper.classList.add('is-open');
      button.setAttribute('aria-expanded', 'true');
      highlight(Math.max(select.selectedIndex, 0));
    }
    function choose(index) {
      select.selectedIndex = index;
      button.removeAttribute('aria-invalid');
      select.dispatchEvent(new Event('change', {bubbles:true}));
      close();
      button.focus();
    }
    closeOthers.add(close);
    button.addEventListener('click', () => list.hidden ? open() : close());
    button.addEventListener('blur', close);
    let search = '', searchTimer;
    button.addEventListener('keydown', event => {
      if (['ArrowDown','ArrowUp','Home','End','Enter',' ','Escape'].includes(event.key)) {
        event.preventDefault();
        if (event.key === 'Escape') { close(); return; }
        if (list.hidden) { open(); return; }
        if (event.key === 'Enter' || event.key === ' ') { choose(active); return; }
                let nextIndex;

        if (event.key === 'Home') {
          nextIndex = 0;
        } else if (event.key === 'End') {
          nextIndex = options.length - 1;
        } else {
          nextIndex = active + (event.key === 'ArrowDown' ? 1 : -1);
        }

        highlight(nextIndex);
      } else if (event.key === 'Tab') close();
      else if (event.key.length === 1 && !event.ctrlKey && !event.metaKey && !event.altKey) {
        event.preventDefault();
        if (list.hidden) open();
        clearTimeout(searchTimer);
        search += event.key.toLowerCase();
        const found = Array.from(select.options).findIndex(option => option.textContent.trim().toLowerCase().startsWith(search));
        if (found >= 0) highlight(found);
        searchTimer = setTimeout(() => { search = ''; }, 700);
      }
    });
    select.addEventListener('change', sync);
    select.addEventListener('invalid', event => {
      event.preventDefault();
      button.setAttribute('aria-invalid', 'true');
      const first = select.form.querySelector('select:invalid');
      if (first === select) { button.focus(); open(); }
    });
    select.form?.addEventListener('reset', () => setTimeout(() => { close(); sync(); }, 0));
    wrapper.append(button, list);
    select.classList.add('enhanced-native');
    select.tabIndex = -1;
    select.setAttribute('aria-hidden', 'true');
    sync();
  });
  document.addEventListener('click', event => {
    if (!event.target.closest('.custom-select')) closeOthers.forEach(close => close());
  });
})();
