// Interactive scrollytelling and Apple-style workflow controls for photo_attendance
document.addEventListener('DOMContentLoaded', () => {
    const revealElements = document.querySelectorAll('.reveal-up, .reveal-scale');

    const revealObserver = new IntersectionObserver(
        (entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('revealed');
                    revealObserver.unobserve(entry.target);
                }
            });
        },
        { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
    );

    revealElements.forEach((el) => revealObserver.observe(el));

    // Faculty workflow segmented step switcher
    const stepsData = [
        {
            badge: 'Step 01',
            title: 'Secure Faculty Authentication',
            desc: 'Sign in or register in seconds. Passwords are protected using salted bcrypt hashing and backed by resilient Supabase queries with automatic retry handling.',
            points: ['Salted bcrypt password verification', 'Dedicated Faculty Workspace & session state']
        },
        {
            badge: 'Step 02',
            title: 'Unified Faculty Dashboard',
            desc: 'Switch effortlessly between taking AI attendance, managing subjects, and auditing stored attendance logs in one clean workspace.',
            points: ['Zero clutter segmented navigation', 'Live subject enrollment and session counts']
        },
        {
            badge: 'Step 03',
            title: 'Instant Subject Creation',
            desc: 'Define a subject code, course title, and section. photo_attendance provisions enrollment tracking and attendance history automatically.',
            points: ['Unique subject join codes', 'Real-time PostgreSQL persistence']
        },
        {
            badge: 'Step 04',
            title: 'QR Code & Link Sharing',
            desc: 'Generate a scannable QR code and deep link for any course so students can join in one tap right after biometric check-in.',
            points: ['Auto-enroll via ?join-code query param', 'High-contrast PNG QR generation via segno']
        },
        {
            badge: 'Step 05',
            title: 'Multi-Face Classroom Scanning',
            desc: 'Capture webcam snapshots or upload multiple classroom photos. Dlib extracts 128-D descriptors and matches them against enrolled students concurrently.',
            points: ['Linear SVC + 0.60 L2 verification gate', 'Per-photo source attribution before saving']
        },
        {
            badge: 'Step 06',
            title: 'Sequential Voice ID Roll Call',
            desc: 'Record classroom audio and let Librosa + Resemblyzer split speech segments and match each speaker strictly against the course roster.',
            points: ['Silence-based utterance segmentation (top_db=30)', 'Speaker similarity threshold of 0.65']
        },
        {
            badge: 'Step 07',
            title: 'Actionable Attendance Records',
            desc: 'Audit every class session grouped by timestamp, subject, and attendance ratio—ready for faculty review anytime.',
            points: ['Session-grouped present/total counts', 'Review & discard safety dialog before commit']
        }
    ];

    const segButtons = document.querySelectorAll('.seg-btn');
    const stepBadge = document.getElementById('step-badge');
    const stepTitle = document.getElementById('step-title');
    const stepDesc = document.getElementById('step-desc');
    const stepPoints = document.getElementById('step-points');
    const stepImage = document.getElementById('step-image');

    segButtons.forEach((btn) => {
        btn.addEventListener('click', () => {
            const idx = Number(btn.dataset.step);
            const data = stepsData[idx];
            if (!data || !stepImage) return;

            segButtons.forEach((b) => {
                b.classList.remove('active');
                b.setAttribute('aria-selected', 'false');
            });
            btn.classList.add('active');
            btn.setAttribute('aria-selected', 'true');

            stepBadge.textContent = data.badge;
            stepTitle.textContent = data.title;
            stepDesc.textContent = data.desc;
            stepPoints.innerHTML = data.points.map((pt) => `<li>${pt}</li>`).join('');

            const nextSrc = stepImage.getAttribute(`data-img-${idx}`);
            if (nextSrc) {
                stepImage.style.opacity = '0.35';
                setTimeout(() => {
                    stepImage.src = nextSrc;
                    stepImage.style.opacity = '1';
                }, 120);
            }
        });
    });
});
