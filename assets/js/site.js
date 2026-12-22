(() => {
    const navbar = document.querySelector('#masthead .primary-navbar');
    function updateNavbarScroll() {
        if (navbar) navbar.classList.toggle('is-scrolled', window.scrollY > 24);
    }
    updateNavbarScroll();
    window.addEventListener('scroll', updateNavbarScroll, { passive: true });

    for (const link of document.querySelectorAll('a[href^="http://"], a[href^="https://"]')) {
        try {
            const url = new URL(link.href);
            if (url.origin !== location.origin) {
                link.setAttribute('target', '_blank');
                link.setAttribute('rel', 'noopener noreferrer');
            }
        } catch {}
    }

    const tabs = [...document.querySelectorAll('.us-side-nav a[data-tab]')];
    const panels = [...document.querySelectorAll('[data-tab-panel]')];
    if (tabs.length && panels.length) {
        function activateTab(name, updateHash) {
            const target = panels.some(p => p.dataset.tabPanel === name) ? name : panels[0].dataset.tabPanel;
            for (const tab of tabs) {
                const active = tab.dataset.tab === target;
                tab.classList.toggle('is-active', active);
                tab.setAttribute('aria-selected', String(active));
                tab.setAttribute('tabindex', active ? '0' : '-1');
            }
            for (const panel of panels) {
                panel.hidden = panel.dataset.tabPanel !== target;
            }
            if (updateHash && history.replaceState) {
                history.replaceState(null, '', '#' + target);
            }
        }
        const initial = location.hash ? location.hash.slice(1) : panels[0].dataset.tabPanel;
        activateTab(initial, false);
        for (let i = 0; i < tabs.length; i++) {
            const tab = tabs[i];
            tab.addEventListener('click', event => {
                event.preventDefault();
                activateTab(tab.dataset.tab, true);
            });
            tab.addEventListener('keydown', event => {
                let next = -1;
                if (event.key === 'ArrowRight' || event.key === 'ArrowDown') next = (i + 1) % tabs.length;
                else if (event.key === 'ArrowLeft' || event.key === 'ArrowUp') next = (i - 1 + tabs.length) % tabs.length;
                if (next >= 0) {
                    event.preventDefault();
                    activateTab(tabs[next].dataset.tab, true);
                    tabs[next].focus();
                }
            });
        }
        window.addEventListener('hashchange', () => {
            if (location.hash) activateTab(location.hash.slice(1), false);
        });
    }

    const menuButton = document.querySelector('#masthead .navbar-toggler');
    const menu = document.getElementById('navbar-collapse-1');
    function setMenu(open) {
        if (!menu || !menuButton) return;
        if (open) {
            const header = menuButton.closest('nav');
            menu.style.setProperty('--us-menu-top', `${header.getBoundingClientRect().bottom}px`);
        }
        menu.classList.toggle('open', open);
        menuButton.setAttribute('aria-expanded', String(open));
    }
    menuButton?.addEventListener('click', () => {
        setMenu(menuButton.getAttribute('aria-expanded') !== 'true');
    });
    document.addEventListener('keydown', event => {
        if (event.key === 'Escape' && menuButton?.getAttribute('aria-expanded') === 'true') {
            setMenu(false);
            menuButton.focus();
        }
    });

    const search = document.querySelector('[data-archive-search]');
    if (!search) return;
    const query = new URLSearchParams(location.search).get('s')?.trim() || '';
    const status = search.querySelector('[role="status"]');
    const results = search.querySelector('ol');
    search.querySelector('input[type="search"]').value = query;
    if (!query) return;

    const words = query.toLowerCase().split(/\s+/).slice(0, 12);
    status.textContent = 'Searching...';
    fetch(search.dataset.archiveSearch)
        .then(r => {
            if (!r.ok) throw new Error();
            return r.json();
        })
        .then(entries => {
            const matches = [];
            for (const [title, path, body] of entries) {
                const heading = title.toLowerCase();
                const text = body.toLowerCase();
                if (words.some(w => !heading.includes(w) && !text.includes(w))) continue;
                const score = words.reduce((sum, w) => sum + (heading.includes(w) ? 5 : 1), 0);
                matches.push({ title, path, body, text, score });
            }
            matches.sort((a, b) => b.score - a.score);
            const rendered = matches.slice(0, 50);
            status.textContent = matches.length > 50
                ? `Showing 50 of ${matches.length} results.`
                : `${matches.length} ${matches.length === 1 ? 'result' : 'results'}.`;
            for (const { title, path, body, text } of rendered) {
                const item = document.createElement('li');
                const link = document.createElement('a');
                link.href = path;
                link.textContent = title;
                const summary = document.createElement('p');
                const start = Math.max(0, text.indexOf(words[0]) - 70);
                const excerpt = body.slice(start, start + 210).trim();
                summary.textContent = (start ? '...' : '') + excerpt + (start + 210 < body.length ? '...' : '');
                item.append(link, summary);
                results.append(item);
            }
        })
        .catch(() => { status.textContent = 'Search is temporarily unavailable.'; });
})();
