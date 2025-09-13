# Create the JavaScript file for interactive features

js_content = """// Memorial Website Interactive Features

document.addEventListener('DOMContentLoaded', function() {
    
    // Smooth scroll animation for elements when they come into view
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    // Observe all sections for scroll animations
    const sections = document.querySelectorAll('.content-card, .story-card, .polaroid');
    sections.forEach(section => {
        section.style.opacity = '0';
        section.style.transform = 'translateY(30px)';
        section.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(section);
    });

    // Polaroid hover effects with gentle rotation
    const polaroids = document.querySelectorAll('.polaroid');
    
    polaroids.forEach(polaroid => {
        // Add click event for gentle shake animation
        polaroid.addEventListener('click', function() {
            this.style.animation = 'gentleShake 0.5s ease-in-out';
            setTimeout(() => {
                this.style.animation = '';
            }, 500);
        });

        // Enhanced hover effects
        polaroid.addEventListener('mouseenter', function() {
            this.style.zIndex = '100';
            this.style.transform = 'scale(1.05) rotate(0deg)';
        });

        polaroid.addEventListener('mouseleave', function() {
            this.style.zIndex = 'auto';
            // Restore original rotation
            const originalRotation = this.dataset.rotation || getOriginalRotation(this);
            this.style.transform = `scale(1) ${originalRotation}`;
        });
    });

    // Function to get original rotation based on nth-child
    function getOriginalRotation(element) {
        const index = Array.from(element.parentNode.children).indexOf(element);
        if (index % 2 === 1) return 'rotate(2deg)';
        if ((index + 1) % 3 === 0) return 'rotate(0deg)';
        if ((index + 1) % 4 === 0) return 'rotate(3deg)';
        if ((index + 1) % 5 === 0) return 'rotate(-3deg)';
        if ((index + 1) % 6 === 0) return 'rotate(1deg)';
        return 'rotate(-2deg)';
    }

    // Floating hearts animation
    function createFloatingHeart() {
        const heart = document.createElement('div');
        heart.innerHTML = '💝';
        heart.style.position = 'fixed';
        heart.style.left = Math.random() * 100 + '%';
        heart.style.top = '100%';
        heart.style.fontSize = '20px';
        heart.style.pointerEvents = 'none';
        heart.style.zIndex = '1000';
        heart.style.animation = 'floatUp 4s ease-out forwards';
        heart.style.opacity = '0.7';
        
        document.body.appendChild(heart);
        
        setTimeout(() => {
            document.body.removeChild(heart);
        }, 4000);
    }

    // Create floating hearts periodically
    setInterval(createFloatingHeart, 3000);

    // Add gentle parallax effect to the stars
    window.addEventListener('scroll', function() {
        const scrolled = window.pageYOffset;
        const stars = document.querySelector('.stars');
        if (stars) {
            stars.style.transform = `translateY(${scrolled * 0.1}px)`;
        }
    });

    // Add typing effect to the main title
    function typeWriter(element, text, speed = 100) {
        let i = 0;
        element.innerHTML = '';
        function type() {
            if (i < text.length) {
                element.innerHTML += text.charAt(i);
                i++;
                setTimeout(type, speed);
            }
        }
        type();
    }

    // Apply typing effect to title after a delay
    setTimeout(() => {
        const title = document.querySelector('.main-title');
        if (title) {
            const originalText = title.textContent;
            typeWriter(title, originalText, 150);
        }
    }, 500);

    // Add gentle bounce animation to story cards
    const storyCards = document.querySelectorAll('.story-card');
    storyCards.forEach((card, index) => {
        card.addEventListener('mouseenter', function() {
            this.style.animation = 'gentleBounce 0.6s ease-in-out';
        });
        
        card.addEventListener('animationend', function() {
            this.style.animation = '';
        });
    });

    // Add sparkle effect on quote section
    const quote = document.querySelector('.quote');
    if (quote) {
        quote.addEventListener('mouseenter', function() {
            createSparkles(this);
        });
    }

    function createSparkles(element) {
        for (let i = 0; i < 5; i++) {
            setTimeout(() => {
                const sparkle = document.createElement('div');
                sparkle.innerHTML = '✨';
                sparkle.style.position = 'absolute';
                sparkle.style.left = Math.random() * element.offsetWidth + 'px';
                sparkle.style.top = Math.random() * element.offsetHeight + 'px';
                sparkle.style.pointerEvents = 'none';
                sparkle.style.animation = 'sparkle 1s ease-out forwards';
                sparkle.style.zIndex = '1001';
                
                element.style.position = 'relative';
                element.appendChild(sparkle);
                
                setTimeout(() => {
                    if (sparkle.parentNode) {
                        sparkle.parentNode.removeChild(sparkle);
                    }
                }, 1000);
            }, i * 200);
        }
    }

    // Add gentle color transition to section titles
    const sectionTitles = document.querySelectorAll('.section-title');
    sectionTitles.forEach(title => {
        title.addEventListener('mouseenter', function() {
            this.style.color = '#ff69b4';
            this.style.transition = 'color 0.3s ease';
        });
        
        title.addEventListener('mouseleave', function() {
            this.style.color = '#8b4d8b';
        });
    });

    // Lazy loading for images (if you add real images later)
    const images = document.querySelectorAll('img');
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.style.opacity = '1';
                img.style.transition = 'opacity 0.5s ease';
                observer.unobserve(img);
            }
        });
    });

    images.forEach(img => {
        img.style.opacity = '0.5';
        imageObserver.observe(img);
    });

    // Add smooth scroll for navigation (if you add navigation later)
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Console message for the person creating the website
    console.log('💕 This website was created with love and care 💕');
    console.log('Remember to replace the placeholder images with real photos');
    console.log('Each photo should be named: photo1.jpg, photo2.jpg, etc.');
    console.log('Recommended image size: 300x200 pixels for best results');
    
});

// CSS Animations added via JavaScript
const style = document.createElement('style');
style.textContent = `
    @keyframes gentleShake {
        0%, 100% { transform: translateX(0) rotate(0deg) scale(1.05); }
        25% { transform: translateX(-2px) rotate(-1deg) scale(1.05); }
        75% { transform: translateX(2px) rotate(1deg) scale(1.05); }
    }
    
    @keyframes gentleBounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-5px); }
    }
    
    @keyframes floatUp {
        0% {
            transform: translateY(0) rotate(0deg);
            opacity: 0.7;
        }
        100% {
            transform: translateY(-100vh) rotate(360deg);
            opacity: 0;
        }
    }
    
    @keyframes sparkle {
        0% {
            transform: scale(0) rotate(0deg);
            opacity: 1;
        }
        50% {
            transform: scale(1) rotate(180deg);
            opacity: 1;
        }
        100% {
            transform: scale(0) rotate(360deg);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);