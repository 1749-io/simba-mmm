const menu = document.querySelector('[data-menu-trigger]');
const navigation = document.getElementById('docs-navigation');
if (menu && navigation) {
  document.body.classList.add('menu-ready');
  menu.hidden = false;
  menu.addEventListener('click', () => {
    const open = navigation.classList.toggle('is-open');
    menu.setAttribute('aria-expanded', String(open));
  });
}

const article = document.querySelector('[data-article]');
const contents = document.querySelector('[data-contents]');
if (article && contents) {
  for (const table of article.querySelectorAll('table')) {
    const wrapper = document.createElement('div');
    wrapper.className = 'table-wrap';
    table.before(wrapper);
    wrapper.append(table);
    if (table.getBoundingClientRect().width > wrapper.clientWidth) {
      wrapper.tabIndex = 0;
      wrapper.setAttribute('role', 'region');
      wrapper.setAttribute('aria-label', 'Scrollable table');
    }
  }
  const list = contents.querySelector('ul');
  for (const heading of article.querySelectorAll('h2[id], h3[id]')) {
    const item = document.createElement('li');
    if (heading.tagName === 'H3') item.className = 'subheading';
    const link = document.createElement('a');
    link.href = '#' + encodeURIComponent(heading.id);
    link.textContent = heading.textContent.trim();
    item.append(link);
    list.append(item);
  }
  contents.hidden = list.children.length === 0;
  if (list.children.length) {
    const narrow = window.matchMedia('(max-width: 1120px)');
    const firstSection = article.querySelector('h2, h3');
    function placeContents() {
      if (narrow.matches && firstSection) firstSection.before(contents);
      else article.after(contents);
    }
    placeContents();
    narrow.addEventListener('change', placeContents);
  }
}

const trigger = document.querySelector('[data-search-trigger]');
const dialog = document.querySelector('[data-search-dialog]');
if (trigger && dialog && typeof dialog.showModal === 'function') {
  const field = dialog.querySelector('input');
  const results = dialog.querySelector('[data-search-results]');
  const status = dialog.querySelector('[data-search-status]');
  let indexPromise;
  let edit = 0;

  function loadIndex() {
    if (!indexPromise) {
      indexPromise = fetch(dialog.dataset.index).then(response => {
        if (!response.ok) throw new Error('Search index unavailable');
        return response.json();
      }).catch(error => {
        indexPromise = undefined;
        throw error;
      });
    }
    return indexPromise;
  }

  function normalise(text) {
    return text.toLowerCase().replace(/([a-z]+)z([a-z]+)/g, '$1s$2');
  }

  function search(pages, query) {
    const words = normalise(query).split(/\s+/).filter(Boolean);
    return pages.map(page => {
      const title = normalise(page.title);
      const section = normalise(page.section);
      const body = normalise(page.text);
      const scores = words.map(word => title.includes(word) ? 8 : section.includes(word) ? 3 : body.includes(word) ? 1 : 0);
      return { page, score: scores.every(Boolean) ? scores.reduce((total, score) => total + score, 0) : 0 };
    }).filter(entry => entry.score > 0).sort((a, b) => b.score - a.score);
  }

  async function render() {
    const version = ++edit;
    const query = field.value.trim();
    results.replaceChildren();
    status.textContent = query ? 'Searchingâ€¦' : 'Search by a task, tool or concept.';
    if (!query) return;
    try {
      const matches = search(await loadIndex(), query);
      if (version !== edit) return;
      status.textContent = matches.length === 0 ? 'No matching guides. Try a shorter search.'
        : matches.length > 10 ? 'Showing the first 10 matches.'
        : matches.length === 1 ? '1 guide found.' : matches.length + ' guides found.';
      for (const { page } of matches.slice(0, 10)) {
        const item = document.createElement('li');
        const link = document.createElement('a');
        const section = document.createElement('small');
        link.href = page.url;
        link.textContent = page.title;
        section.textContent = page.section;
        link.append(section);
        item.append(link);
        results.append(item);
      }
    } catch {
      if (version === edit) status.textContent = 'Search is temporarily unavailable. Browse the documentation from the navigation.';
    }
  }

  function openSearch() {
    dialog.showModal();
    field.focus();
    render();
  }

  trigger.hidden = false;
  trigger.addEventListener('click', openSearch);
  field.addEventListener('input', render);
  dialog.addEventListener('close', () => trigger.focus());
  document.addEventListener('keydown', event => {
    const target = event.target;
    if (event.key === '/' && !event.ctrlKey && !event.metaKey && !event.altKey && !dialog.open
      && !target.closest('input, textarea, select, [contenteditable]')) {
      event.preventDefault();
      openSearch();
    }
  });
}
