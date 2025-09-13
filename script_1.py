# Create the CSS file with polaroid effects and wholesome aesthetic

css_content = """/* Reset and Base Styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Lato', sans-serif;
    background: linear-gradient(135deg, #ffeef8 0%, #f0f8ff 50%, #fff5f5 100%);
    min-height: 100vh;
    color: #5a4a4a;
    position: relative;
    overflow-x: hidden;
}

/* Animated Stars Background */
.stars {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 1;
}

.stars::before {
    content: '';
    position: absolute;
    width: 2px;
    height: 2px;
    background: #ffb6c1;
    border-radius: 50%;
    box-shadow: 
        100px 200px 0 #ffb6c1,
        300px 100px 0 #dda0dd,
        500px 300px 0 #f0e68c,
        700px 150px 0 #ffb6c1,
        900px 250px 0 #dda0dd,
        200px 400px 0 #f0e68c,
        600px 450px 0 #ffb6c1,
        800px 350px 0 #dda0dd,
        1100px 200px 0 #f0e68c,
        1300px 400px 0 #ffb6c1;
    animation: twinkle 3s infinite ease-in-out;
}

@keyframes twinkle {
    0%, 100% { opacity: 0.3; }
    50% { opacity: 1; }
}

/* Hero Section */
.hero {
    background: linear-gradient(rgba(255, 182, 193, 0.3), rgba(240, 248, 255, 0.5));
    padding: 100px 20px;
    text-align: center;
    position: relative;
    z-index: 2;
}

.hero-content {
    max-width: 800px;
    margin: 0 auto;
}

.main-title {
    font-family: 'Dancing Script', cursive;
    font-size: 4rem;
    color: #8b4d8b;
    margin-bottom: 20px;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    animation: fadeInUp 1s ease-out;
}

.subtitle {
    font-size: 1.3rem;
    color: #6b5b73;
    margin-bottom: 30px;
    font-weight: 300;
    animation: fadeInUp 1s ease-out 0.3s both;
}

.heart {
    font-size: 3rem;
    animation: heartbeat 2s infinite ease-in-out;
}

@keyframes heartbeat {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.1); }
}

@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Container */
.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
    position: relative;
    z-index: 2;
}

/* Section Titles */
.section-title {
    font-family: 'Dancing Script', cursive;
    font-size: 2.5rem;
    color: #8b4d8b;
    text-align: center;
    margin-bottom: 50px;
    position: relative;
}

.section-title::after {
    content: '';
    display: block;
    width: 100px;
    height: 3px;
    background: linear-gradient(90deg, #ffb6c1, #dda0dd);
    margin: 15px auto;
    border-radius: 2px;
}

/* Polaroid Photo Gallery */
.photo-gallery {
    padding: 80px 0;
}

.polaroid-container {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 40px;
    margin-top: 60px;
}

.polaroid {
    background: #fff;
    padding: 20px 20px 60px 20px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.15);
    border-radius: 3px;
    position: relative;
    transform: rotate(-2deg);
    transition: all 0.3s ease;
    cursor: pointer;
    max-width: 250px;
}

.polaroid:nth-child(even) {
    transform: rotate(2deg);
}

.polaroid:nth-child(3n) {
    transform: rotate(0deg);
    top: -10px;
}

.polaroid:nth-child(4n) {
    transform: rotate(3deg);
    right: 5px;
}

.polaroid:nth-child(5n) {
    transform: rotate(-3deg);
    left: -5px;
    top: 10px;
}

.polaroid:nth-child(6n) {
    transform: rotate(1deg);
    top: 5px;
}

.polaroid:hover {
    transform: scale(1.1) rotate(0deg);
    z-index: 10;
    box-shadow: 0 20px 40px rgba(0,0,0,0.25);
}

.polaroid img {
    width: 100%;
    height: 200px;
    object-fit: cover;
    border-radius: 2px;
    background: linear-gradient(45deg, #f0f0f0, #e0e0e0);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.9rem;
    color: #999;
}

.polaroid-caption {
    position: absolute;
    bottom: 20px;
    left: 20px;
    right: 20px;
    font-family: 'Dancing Script', cursive;
    font-size: 1.1rem;
    color: #5a4a4a;
    text-align: center;
    line-height: 1.3;
}

/* Content Cards */
.content-card {
    background: rgba(255, 255, 255, 0.9);
    padding: 50px;
    border-radius: 20px;
    box-shadow: 0 15px 35px rgba(0,0,0,0.1);
    margin: 40px 0;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.2);
}

.description {
    font-size: 1.1rem;
    line-height: 1.8;
    margin-bottom: 25px;
    color: #6b5b73;
    text-align: justify;
}

/* Stories Section */
.stories-section {
    padding: 80px 0;
}

.story-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 30px;
    margin-top: 50px;
}

.story-card {
    background: rgba(255, 255, 255, 0.9);
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.2);
}

.story-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 35px rgba(0,0,0,0.15);
}

.story-icon {
    font-size: 2.5rem;
    margin-bottom: 15px;
    text-align: center;
}

.story-card h3 {
    font-family: 'Dancing Script', cursive;
    font-size: 1.5rem;
    color: #8b4d8b;
    margin-bottom: 15px;
    text-align: center;
}

.story-card p {
    font-size: 1rem;
    line-height: 1.6;
    color: #6b5b73;
    text-align: justify;
}

/* About and Legacy Sections */
.about-section, .legacy-section {
    padding: 80px 0;
}

.quote {
    background: linear-gradient(135deg, #ffb6c1, #dda0dd);
    padding: 30px;
    border-radius: 15px;
    margin-top: 30px;
    position: relative;
}

.quote::before {
    content: '"';
    font-size: 4rem;
    color: rgba(255, 255, 255, 0.3);
    position: absolute;
    top: 10px;
    left: 20px;
    font-family: serif;
}

.quote p {
    color: white;
    font-style: italic;
    font-size: 1.1rem;
    line-height: 1.6;
    text-align: center;
    margin-left: 30px;
}

/* Footer */
.footer {
    background: linear-gradient(135deg, #8b4d8b, #6b5b73);
    padding: 50px 20px;
    text-align: center;
    color: white;
    position: relative;
    z-index: 2;
}

.footer-content p {
    margin-bottom: 10px;
    font-size: 1.1rem;
}

.dates {
    font-style: italic;
    opacity: 0.8;
}

/* Responsive Design */
@media (max-width: 768px) {
    .main-title {
        font-size: 2.5rem;
    }
    
    .subtitle {
        font-size: 1.1rem;
    }
    
    .section-title {
        font-size: 2rem;
    }
    
    .polaroid-container {
        gap: 20px;
    }
    
    .polaroid {
        max-width: 200px;
    }
    
    .content-card {
        padding: 30px;
    }
    
    .story-grid {
        grid-template-columns: 1fr;
        gap: 20px;
    }
    
    .quote {
        padding: 20px;
    }
    
    .quote p {
        margin-left: 20px;
        font-size: 1rem;
    }
}

@media (max-width: 480px) {
    .hero {
        padding: 60px 20px;
    }
    
    .main-title {
        font-size: 2rem;
    }
    
    .content-card {
        padding: 20px;
    }
    
    .story-card {
        padding: 20px;
    }
}

/* Animation for scroll effects */
@keyframes slideInFromLeft {
    0% {
        transform: translateX(-100%);
        opacity: 0;
    }
    100% {
        transform: translateX(0);
        opacity: 1;
    }
}

@keyframes slideInFromRight {
    0% {
        transform: translateX(100%);
        opacity: 0;
    }
    100% {
        transform: translateX(0);
        opacity: 1;
    }
}

/* Smooth scrolling */
html {
    scroll-behavior: smooth;
}

/* Custom scrollbar */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: #f1f1f1;
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(135deg, #ffb6c1, #dda0dd);
    border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(135deg, #ff69b4, #9370db);
}"""

# Save CSS file
with open('styles.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

print("✅ CSS file created: styles.css")