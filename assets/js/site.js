(() => {
    for (const link of document.querySelectorAll('a[href^="http://"], a[href^="https://"]')) {
        try {
            const url = new URL(link.href);
            if (url.origin !== location.origin) {
                link.setAttribute('target', '_blank');
                link.setAttribute('rel', 'noopener noreferrer');
            }
        } catch {}
    }

    const tabs = [...document.querySelectorAll('.p-tabs__link[data-tab]')];
    const panels = [...document.querySelectorAll('[data-tab-panel]')];
    if (tabs.length && panels.length) {
        function activateTab(name, updateHash) {
            const target = panels.some(p => p.dataset.tabPanel === name) ? name : panels[0].dataset.tabPanel;
            for (const tab of tabs) {
                const active = tab.dataset.tab === target;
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

    const navigation = document.getElementById('navigation');
    const menuButton = navigation?.querySelector('.us-menu-toggle button');
    function setMenu(open) {
        navigation.classList.toggle('has-menu-open', open);
        menuButton.setAttribute('aria-expanded', String(open));
    }
    menuButton?.addEventListener('click', () => {
        setMenu(menuButton.getAttribute('aria-expanded') !== 'true');
    });
    const helpMenu = document.getElementById('help-menu');
    const helpButton = helpMenu?.querySelector('.p-side-navigation__toggle');
    const helpClose = helpMenu?.querySelector('.p-side-navigation__toggle--in-drawer');
    function setHelpMenu(open) {
        helpMenu.classList.toggle('is-drawer-expanded', open);
        helpMenu.classList.toggle('is-drawer-hidden', !open);
        helpButton.setAttribute('aria-expanded', String(open));
        (open ? helpClose : helpButton).focus();
    }
    if (helpMenu) {
        helpMenu.classList.add('is-drawer-hidden');
        helpButton.addEventListener('click', () => setHelpMenu(true));
        helpClose.addEventListener('click', () => setHelpMenu(false));
        helpMenu.querySelector('.p-side-navigation__overlay').addEventListener('click', () => setHelpMenu(false));
        helpMenu.addEventListener('keydown', event => {
            if (event.key === 'Escape' && helpMenu.classList.contains('is-drawer-expanded')) setHelpMenu(false);
        });
    }

    document.addEventListener('keydown', event => {
        if (event.key === 'Escape' && menuButton?.getAttribute('aria-expanded') === 'true') {
            setMenu(false);
            menuButton.focus();
        }
    });

    for (const link of document.querySelectorAll('a[href^="https://cdimage.ubuntu.com/ubuntustudio/"]')) {
        link.addEventListener('click', () => {
            if (!window.goatcounter?.count) return;
            const file = new URL(link.href).pathname.split('/').filter(Boolean).pop();
            if (!file || (!file.endsWith('.iso') && !file.endsWith('.torrent'))) return;
            window.goatcounter.count({
                path: 'download/' + file,
                title: 'Download ' + file,
                event: true,
            });
        });
    }

    const search = document.querySelector('[data-archive-search]');
    if (!search) return;
    const query = new URLSearchParams(location.search).get('s')?.trim() || '';
    const status = search.querySelector('[role="status"]');
    const results = search.querySelector('.us-results');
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
            for (const [title, path, body, archive] of entries) {
                const heading = title.toLowerCase();
                const text = body.toLowerCase();
                if (words.some(w => !heading.includes(w) && !text.includes(w))) continue;
                const score = words.reduce((sum, w) => sum + (heading.includes(w) ? 5 : 1), 0);
                matches.push({ title, path, body, text, score, archive: archive || 0 });
            }
            matches.sort((a, b) => a.archive - b.archive || b.score - a.score);
            const rendered = matches.slice(0, 50);
            status.textContent = matches.length > 50
                ? `Showing 50 of ${matches.length} results.`
                : `${matches.length} ${matches.length === 1 ? 'result' : 'results'}.`;
            for (const { title, path, body, text, archive } of rendered) {
                const item = document.createElement('li');
                item.className = 'p-list__item';
                const link = document.createElement('a');
                link.href = path;
                link.textContent = archive ? `${title} (archive)` : title;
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
