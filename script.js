// 1. HAMBURGER MENU
const hamburger = document.getElementById('hamburger');
const navMenu = document.getElementById('nav-menu');

if (hamburger) {
    hamburger.addEventListener('click', () => {
        navMenu.classList.toggle('active');
        const icon = hamburger.querySelector('i');
        if(navMenu.classList.contains('active')){
            icon.classList.remove('fa-bars');
            icon.classList.add('fa-times');
        } else {
            icon.classList.remove('fa-times');
            icon.classList.add('fa-bars');
        }
    });
}

// 2. TYPING EFFECT (Home Page)
const typingText = document.getElementById('typing-text');
if (typingText) {
    const words = ["Kiswahili Teacher", "History Teacher", "Educator", "Mentor"];
    let wordIndex = 0;
    let charIndex = 0;
    let isDeleting = false;

    function type() {
        const currentWord = words[wordIndex];
        
        if (isDeleting) {
            typingText.textContent = currentWord.substring(0, charIndex - 1);
            charIndex--;
        } else {
            typingText.textContent = currentWord.substring(0, charIndex + 1);
            charIndex++;
        }

        if (!isDeleting && charIndex === currentWord.length) {
            isDeleting = true;
            setTimeout(type, 2000); // Pause at end of word
        } else if (isDeleting && charIndex === 0) {
            isDeleting = false;
            wordIndex = (wordIndex + 1) % words.length;
            setTimeout(type, 500); // Pause before typing next word
        } else {
            setTimeout(type, isDeleting ? 50 : 100);
        }
    }
    type();
}

// 3. SCROLL REVEAL ANIMATION (All Pages)
// This makes cards fade in as you scroll down
const revealElements = document.querySelectorAll('.skill-card, .service-card, .gallery-item, .about-content');

const revealObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('reveal-active');
            observer.unobserve(entry.target); // Stop observing once revealed
        }
    });
}, { rootMargin: "0px", threshold: 0.1 });

revealElements.forEach(el => {
    el.classList.add('reveal'); // Add initial hidden class
    revealObserver.observe(el);
});