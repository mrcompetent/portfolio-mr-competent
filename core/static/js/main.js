document.addEventListener('DOMContentLoaded', () => {
    // 1. Theme Toggle (Warm Milk Light default <-> Dark)
    const themeToggle = document.getElementById('theme-toggle');
    const rootEl = document.documentElement;

    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            const current = rootEl.getAttribute('data-theme') || 'light';
            const next = current === 'dark' ? 'light' : 'dark';
            rootEl.setAttribute('data-theme', next);
            try {
                localStorage.setItem('portfolio-theme', next);
            } catch (e) {}
        });
    }

    // 2. Sticky/fixed navbar scroll state & Mobile Hamburger Menu
    const navbar = document.getElementById('navbar');
    const syncNavbarScroll = () => {
        if (navbar) {
            navbar.classList.toggle('scrolled', window.scrollY > 20);
        }
    };
    window.addEventListener('scroll', syncNavbarScroll, { passive: true });
    syncNavbarScroll();

    const mobileMenuBtn = document.getElementById('mobile-menu-btn');
    const navLinks = document.getElementById('nav-links');
    if (mobileMenuBtn && navLinks) {
        mobileMenuBtn.addEventListener('click', () => {
            const isOpen = navLinks.classList.toggle('open');
            mobileMenuBtn.setAttribute('aria-expanded', String(isOpen));
        });
        navLinks.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                navLinks.classList.remove('open');
                mobileMenuBtn.setAttribute('aria-expanded', 'false');
            });
        });
    }

    // 3. Scroll reveal animation
    const reveals = document.querySelectorAll('.reveal');
    const revealOnScroll = () => {
        const windowHeight = window.innerHeight;
        reveals.forEach((el) => {
            const elementTop = el.getBoundingClientRect().top;
            if (elementTop < windowHeight - 80) {
                el.classList.add('active');
            }
        });
    };
    window.addEventListener('scroll', revealOnScroll, { passive: true });
    revealOnScroll();

    // 4. Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });

    // 5. Category Filters
    const filterButtons = document.querySelectorAll('.filter-pill');
    const projectCards = document.querySelectorAll('.project-card');
    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            filterButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            const filter = btn.dataset.filter;
            projectCards.forEach(card => {
                const show = filter === 'all' || card.dataset.category === filter;
                card.classList.toggle('hidden', !show);
                if (show) card.classList.add('active');
            });
        });
    });

    // 6. Project Media Stage (Screenshot <-> Video Clip & Website <-> Mobile App)
    const updateStage = (stage) => {
        const platform = stage.dataset.platform || 'web';
        const mode = stage.dataset.mode || 'image';

        const imgUrl = platform === 'app' && stage.dataset.appImg
            ? stage.dataset.appImg
            : stage.dataset.webImg;
        const mp4Url = platform === 'app' && stage.dataset.appMp4
            ? stage.dataset.appMp4
            : stage.dataset.webMp4;
        const rawVidUrl = platform === 'app' && stage.dataset.appVid
            ? stage.dataset.appVid
            : stage.dataset.webVid;

        const imgEl = stage.querySelector('.stage-img');
        const vidEl = stage.querySelector('.stage-video');

        imgEl.src = imgUrl;

        if (mode === 'video') {
            imgEl.classList.add('hidden');
            vidEl.classList.remove('hidden');
            vidEl.poster = imgUrl;
            const sources = vidEl.querySelectorAll('source');
            if (sources[0]) sources[0].src = mp4Url;
            if (sources[1]) sources[1].src = rawVidUrl;
            vidEl.load();
            vidEl.play().catch(() => {});
        } else {
            vidEl.pause();
            vidEl.classList.add('hidden');
            imgEl.classList.remove('hidden');
        }
    };

    document.querySelectorAll('.media-stage').forEach(stage => {
        stage.querySelectorAll('.mode-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                stage.querySelectorAll('.mode-btn').forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
                stage.dataset.mode = btn.dataset.mode;
                updateStage(stage);
            });
        });

        stage.querySelectorAll('.platform-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                stage.querySelectorAll('.platform-btn').forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
                stage.dataset.platform = btn.dataset.platform;
                updateStage(stage);
            });
        });

        const expandBtn = stage.querySelector('.expand-btn');
        if (expandBtn) {
            expandBtn.addEventListener('click', () => openModalFromStage(stage));
        }
    });

    // 7. Lightbox Modal
    const modal = document.getElementById('media-modal');
    const modalBody = document.getElementById('modal-body');
    const modalTitle = document.getElementById('modal-title');
    const modalKicker = document.getElementById('modal-kicker');
    const modalClose = document.getElementById('modal-close');
    const modalBackdrop = document.getElementById('modal-backdrop');

    const openModalFromStage = (stage) => {
        if (!modal || !modalBody) return;
        const platform = stage.dataset.platform || 'web';
        const mode = stage.dataset.mode || 'image';
        const imgUrl = platform === 'app' && stage.dataset.appImg ? stage.dataset.appImg : stage.dataset.webImg;
        const mp4Url = platform === 'app' && stage.dataset.appMp4 ? stage.dataset.appMp4 : stage.dataset.webMp4;
        const rawVidUrl = platform === 'app' && stage.dataset.appVid ? stage.dataset.appVid : stage.dataset.webVid;

        modalTitle.textContent = stage.dataset.title || 'Project Preview';
        modalKicker.textContent = `${stage.dataset.kicker || 'Showcase'} • ${platform === 'app' ? 'Mobile App' : 'Web Platform'}`;

        if (mode === 'video') {
            modalBody.innerHTML = `
                <video controls autoplay loop playsinline poster="${imgUrl}">
                    <source src="${mp4Url}" type="video/mp4">
                    <source src="${rawVidUrl}">
                </video>
            `;
        } else {
            modalBody.innerHTML = `<img src="${imgUrl}" alt="${modalTitle.textContent}">`;
        }
        modal.classList.remove('hidden');
        document.body.style.overflow = 'hidden';
    };

    const closeModal = () => {
        if (!modal) return;
        modal.classList.add('hidden');
        modalBody.innerHTML = '';
        document.body.style.overflow = '';
    };

    if (modalClose) modalClose.addEventListener('click', closeModal);
    if (modalBackdrop) modalBackdrop.addEventListener('click', closeModal);
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && modal && !modal.classList.contains('hidden')) {
            closeModal();
        }
    });
});
