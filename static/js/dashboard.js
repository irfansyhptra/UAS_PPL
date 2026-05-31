/**
 * Dashboard JavaScript
 * Handles: Dark Mode Toggle, Sidebar Toggle
 */

document.addEventListener('DOMContentLoaded', function () {

    // ── Dark Mode Toggle ────────────────────────────────────────────────

    const darkModeToggle = document.getElementById('darkModeToggle');
    const darkModeIcon = document.getElementById('darkModeIcon');
    const htmlElement = document.documentElement;

    // Load saved preference
    const savedTheme = localStorage.getItem('dashboard-theme') || 'light';
    htmlElement.setAttribute('data-bs-theme', savedTheme);
    updateDarkModeIcon(savedTheme);

    if (darkModeToggle) {
        darkModeToggle.addEventListener('click', function () {
            const currentTheme = htmlElement.getAttribute('data-bs-theme');
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';

            htmlElement.setAttribute('data-bs-theme', newTheme);
            localStorage.setItem('dashboard-theme', newTheme);
            updateDarkModeIcon(newTheme);
        });
    }

    function updateDarkModeIcon(theme) {
        if (darkModeIcon) {
            if (theme === 'dark') {
                darkModeIcon.classList.remove('bi-moon-fill');
                darkModeIcon.classList.add('bi-sun-fill');
            } else {
                darkModeIcon.classList.remove('bi-sun-fill');
                darkModeIcon.classList.add('bi-moon-fill');
            }
        }
    }

    // ── Sidebar Toggle ──────────────────────────────────────────────────

    const sidebarToggle = document.getElementById('sidebarToggle');
    const wrapper = document.getElementById('wrapper');

    if (sidebarToggle) {
        sidebarToggle.addEventListener('click', function () {
            // On mobile: toggle sidebar-open class
            if (window.innerWidth < 992) {
                wrapper.classList.toggle('sidebar-open');
            } else {
                // On desktop: toggle sidebar-collapsed class
                wrapper.classList.toggle('sidebar-collapsed');
            }
        });
    }

    // Close sidebar on mobile when clicking outside
    document.addEventListener('click', function (e) {
        if (window.innerWidth < 992 && wrapper.classList.contains('sidebar-open')) {
            const sidebar = document.getElementById('sidebar');
            if (!sidebar.contains(e.target) && !sidebarToggle.contains(e.target)) {
                wrapper.classList.remove('sidebar-open');
            }
        }
    });
});
