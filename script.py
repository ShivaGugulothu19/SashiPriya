# Create a complete memorial website with HTML, CSS, and JavaScript
# This will include polaroid-style photo gallery and wholesome content sections

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>In Loving Memory</title>
    <link rel="stylesheet" href="styles.css">
    <link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@400;700&family=Lato:wght@300;400;700&display=swap" rel="stylesheet">
</head>
<body>
    <div class="stars"></div>
    
    <header class="hero">
        <div class="hero-content">
            <h1 class="main-title">In Loving Memory</h1>
            <p class="subtitle">A beautiful soul who touched every heart she met</p>
            <div class="heart">💝</div>
        </div>
    </header>

    <main class="container">
        <!-- Photo Gallery Section -->
        <section class="photo-gallery">
            <h2 class="section-title">Cherished Memories</h2>
            <div class="polaroid-container">
                <div class="polaroid">
                    <img src="photo1.jpg" alt="Beautiful moment">
                    <div class="polaroid-caption">Her radiant smile that lit up every room</div>
                </div>
                <div class="polaroid">
                    <img src="photo2.jpg" alt="Family time">
                    <div class="polaroid-caption">Creating magical moments with family</div>
                </div>
                <div class="polaroid">
                    <img src="photo3.jpg" alt="Happy times">
                    <div class="polaroid-caption">Her laughter was pure joy</div>
                </div>
                <div class="polaroid">
                    <img src="photo4.jpg" alt="Special occasion">
                    <div class="polaroid-caption">Celebrating life's precious moments</div>
                </div>
                <div class="polaroid">
                    <img src="photo5.jpg" alt="Peaceful moment">
                    <div class="polaroid-caption">Finding beauty in simple things</div>
                </div>
                <div class="polaroid">
                    <img src="photo6.jpg" alt="With loved ones">
                    <div class="polaroid-caption">Surrounded by love always</div>
                </div>
            </div>
        </section>

        <!-- About Section -->
        <section class="about-section">
            <div class="content-card">
                <h2 class="section-title">A Heart Full of Love</h2>
                <p class="description">
                    She had the most beautiful way of making everyone feel special and loved. Her kitchen always smelled like fresh cookies, and there was always room at her table for one more person. She believed that a warm hug could solve almost any problem, and she was usually right.
                </p>
                <p class="description">
                    Her garden was her sanctuary, where she would spend hours nurturing flowers that seemed to bloom just a little brighter under her care. She had a special gift for remembering everyone's favorite things - your preferred tea, the story that made you laugh, or exactly what you needed to hear on a difficult day.
                </p>
            </div>
        </section>

        <!-- Sweet Stories Section -->
        <section class="stories-section">
            <h2 class="section-title">Sweet & Funny Memories</h2>
            
            <div class="story-grid">
                <div class="story-card">
                    <div class="story-icon">🍪</div>
                    <h3>The Cookie Emergency</h3>
                    <p>She once drove 30 minutes at 10 PM just because her granddaughter mentioned craving her chocolate chip cookies. She arrived with warm cookies and a thermos of milk, saying "Cookie emergencies can't wait until tomorrow!"</p>
                </div>

                <div class="story-card">
                    <div class="story-icon">🌸</div>
                    <h3>The Garden Whisperer</h3>
                    <p>She used to talk to her plants every morning, giving them pep talks and telling them about her day. The neighbors thought she was eccentric, but her garden was the most beautiful on the block. She insisted the plants just needed encouragement to grow.</p>
                </div>

                <div class="story-card">
                    <div class="story-icon">📚</div>
                    <h3>The Story Collector</h3>
                    <p>She kept a little notebook where she wrote down funny things people said. During family gatherings, she'd read from her "book of giggles" and everyone would end up in tears from laughing so hard. She said laughter was the best medicine and she was the neighborhood pharmacist.</p>
                </div>

                <div class="story-card">
                    <div class="story-icon">🎵</div>
                    <h3>The Dancing Queen</h3>
                    <p>Every time her favorite song came on the radio, she would stop whatever she was doing and dance. It didn't matter if she was cooking, cleaning, or even at the grocery store. She said life was too short not to dance when the music moved you.</p>
                </div>

                <div class="story-card">
                    <div class="story-icon">☕</div>
                    <h3>The Tea Time Therapist</h3>
                    <p>Her solution to everything was "Let's have some tea and talk about it." Her kitchen table witnessed more heart-to-heart conversations than any therapist's office. She had an uncanny ability to brew the perfect cup for exactly what you were feeling.</p>
                </div>

                <div class="story-card">
                    <div class="story-icon">💝</div>
                    <h3>The Gift Giver</h3>
                    <p>She would "just happen" to find the perfect little something whenever she was out shopping. A bookmark for someone who loved reading, a funny mug for the coffee lover, a pretty scarf in just the right color. She said giving gifts was her love language, and everyone spoke it fluently with her.</p>
                </div>
            </div>
        </section>

        <!-- Legacy Section -->
        <section class="legacy-section">
            <div class="content-card">
                <h2 class="section-title">Her Beautiful Legacy</h2>
                <p class="description">
                    Though she is no longer with us, her spirit lives on in every act of kindness, every shared meal, every garden that blooms, and every moment we choose love over everything else. She taught us that the smallest gestures often carry the greatest love, and that a life well-lived is measured not in years, but in the hearts touched along the way.
                </p>
                <div class="quote">
                    <p>"She was like sunshine on a cloudy day - you didn't always notice her presence until she was gone, and then you realized how much brighter everything had been with her there."</p>
                </div>
            </div>
        </section>
    </main>

    <footer class="footer">
        <div class="footer-content">
            <p>Forever in our hearts 💕</p>
            <p class="dates">With endless love and beautiful memories</p>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>"""

# Save HTML file
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✅ HTML file created: index.html")