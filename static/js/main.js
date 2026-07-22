document.addEventListener('DOMContentLoaded', function () {
    // ---- Sidebar toggle (mobile) ----
    const sidebar = document.getElementById('sidebar');
    const sidebarToggle = document.getElementById('sidebarToggle');
    if (sidebarToggle && sidebar) {
        sidebarToggle.addEventListener('click', function () {
            sidebar.classList.toggle('show');
        });
    }

    // ---- Dark mode toggle (persisted in-memory + localStorage) ----
    const darkModeToggle = document.getElementById('darkModeToggle');
    const htmlEl = document.documentElement;

    function applyTheme(theme) {
        htmlEl.setAttribute('data-bs-theme', theme);
        if (darkModeToggle) {
            const icon = darkModeToggle.querySelector('i');
            if (icon) {
                icon.className = theme === 'dark' ? 'bi bi-sun-fill' : 'bi bi-moon-stars-fill';
            }
        }
    }

    let savedTheme = 'light';
    try {
        savedTheme = localStorage.getItem('sm_theme') || 'light';
    } catch (e) { /* localStorage unavailable, default to light */ }
    applyTheme(savedTheme);

    if (darkModeToggle) {
        darkModeToggle.addEventListener('click', function () {
            const current = htmlEl.getAttribute('data-bs-theme');
            const next = current === 'dark' ? 'light' : 'dark';
            applyTheme(next);
            try { localStorage.setItem('sm_theme', next); } catch (e) { /* ignore */ }
        });
    }

    // ---- Auto-dismiss toasts ----
    document.querySelectorAll('.toast').forEach(function (toastEl) {
        setTimeout(function () {
            toastEl.classList.remove('show');
        }, 4000);
    });
});
