// Simplicity-First — Minimal site interactivity
(function () {
    'use strict';

    // --- Intersection Observer for scroll animations ---
    const animatedElements = document.querySelectorAll('.animate-on-scroll');
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const canAnimateOnScroll = !prefersReducedMotion && 'IntersectionObserver' in window;

    if (canAnimateOnScroll) {
        document.documentElement.classList.add('motion-safe-reveal');

        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('is-visible');
                        observer.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.1, rootMargin: '0px 0px -40px 0px' }
        );

        animatedElements.forEach((el) => {
            observer.observe(el);
        });
    } else {
        animatedElements.forEach((el) => {
            el.classList.add('is-visible');
        });
    }

    // --- Sticky nav background on scroll ---
    const nav = document.getElementById('main-nav');
    if (nav) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                nav.classList.add('nav-scrolled');
            } else {
                nav.classList.remove('nav-scrolled');
            }
        }, { passive: true });
    }

    // --- Mobile menu toggle ---
    const menuBtn = document.getElementById('mobile-menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');
    if (menuBtn && mobileMenu) {
        menuBtn.addEventListener('click', () => {
            const isOpen = mobileMenu.classList.toggle('is-open');
            menuBtn.classList.toggle('menu-open');
            menuBtn.setAttribute('aria-expanded', isOpen);
            document.body.style.overflow = isOpen ? 'hidden' : '';
        });

        mobileMenu.querySelectorAll('a').forEach((link) => {
            link.addEventListener('click', () => {
                mobileMenu.classList.remove('is-open');
                menuBtn.classList.remove('menu-open');
                menuBtn.setAttribute('aria-expanded', 'false');
                document.body.style.overflow = '';
            });
        });
    }

    // --- Accordion toggle ---
    document.querySelectorAll('.accordion-trigger').forEach((trigger) => {
        trigger.addEventListener('click', () => {
            const content = document.getElementById(trigger.getAttribute('aria-controls'));
            const isOpen = trigger.getAttribute('aria-expanded') === 'true';
            trigger.setAttribute('aria-expanded', !isOpen);
            if (content) {
                content.classList.toggle('is-open');
            }
        });
    });

    // --- Smooth scroll for anchor links (fallback for older browsers) ---
    document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
        anchor.addEventListener('click', (e) => {
            const targetId = anchor.getAttribute('href');
            if (targetId === '#') return;
            const target = document.querySelector(targetId);
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // --- Thank-you modal ---
    const modal = document.getElementById('thank-you-modal');
    const modalCloseBtn = document.getElementById('modal-close-btn');

    function openModal() {
        if (!modal) return;
        modal.classList.add('is-open');
        modal.setAttribute('aria-hidden', 'false');
        document.body.style.overflow = 'hidden';
        if (modalCloseBtn) modalCloseBtn.focus();
    }

    function closeModal() {
        if (!modal) return;
        modal.classList.remove('is-open');
        modal.setAttribute('aria-hidden', 'true');
        document.body.style.overflow = '';
    }

    if (modalCloseBtn) {
        modalCloseBtn.addEventListener('click', closeModal);
    }

    if (modal) {
        modal.addEventListener('click', (e) => {
            if (e.target === modal || e.target.classList.contains('modal-backdrop')) {
                closeModal();
            }
        });
    }

    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && modal && modal.classList.contains('is-open')) {
            closeModal();
        }
    });

    // --- Copy buttons (media kit bios and talk abstracts) ---
    // Delegated so buttons loaded later by htmx (talk modal) work too.
    const copyStatus = document.getElementById('copy-status');
    document.addEventListener('click', async (e) => {
        const btn = e.target.closest('.copy-btn');
        if (!btn) return;
        const source = document.getElementById(btn.dataset.copyTarget);
        const label = btn.querySelector('.copy-btn-label');
        if (!source || !label) return;
        try {
            await navigator.clipboard.writeText(source.textContent.trim());
            label.textContent = 'Copied';
            if (copyStatus) copyStatus.textContent = 'Copied to clipboard.';
        } catch {
            label.textContent = 'Copy failed';
            if (copyStatus) copyStatus.textContent = 'Copy failed. Select the text and copy it manually.';
        }
        setTimeout(() => { label.textContent = 'Copy'; }, 2000);
    });

    // --- Talk detail modal (media kit) ---
    // htmx loads the talk into #talk-modal-content; open the dialog once it lands.
    const talkModal = document.getElementById('talk-modal');
    if (talkModal) {
        document.body.addEventListener('htmx:afterSwap', (e) => {
            if (e.detail.target.id !== 'talk-modal-content') return;
            if (!talkModal.open) talkModal.showModal();
            talkModal.scrollTop = 0;
        });
        // Click on the backdrop closes the dialog.
        talkModal.addEventListener('click', (e) => {
            if (e.target === talkModal) talkModal.close();
        });
        talkModal.addEventListener('close', () => {
            document.getElementById('talk-modal-content').innerHTML = '';
        });
    }

    // --- HTMX subscribe callback ---
    window.onSubscribeComplete = function (event) {
        const response = document.getElementById('subscribe-response');
        if (!response) return;

        const showModal = response.querySelector('[data-show-modal="true"]');
        if (showModal) {
            const form = document.getElementById('subscribe-form');
            if (form) form.style.display = 'none';
            openModal();
        }
    };
})();
