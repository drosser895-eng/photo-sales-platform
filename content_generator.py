#!/usr/bin/env python3
"""
AI Photo Sales Platform Generator
Creates an online marketplace for AI-generated images
"""

import os
import json
import random
from datetime import datetime
from pathlib import Path

# Image categories and descriptions
IMAGE_CATEGORIES = [
    "Abstract Art",
    "Nature Landscapes", 
    "Urban Photography",
    "Fantasy Scenes",
    "Portrait Studies",
    "Architecture",
    "Space & Sci-Fi",
    "Animals & Wildlife",
    "Still Life",
    "Digital Illustrations"
]

def generate_photo_description(category):
    """Generate a description for an AI-generated photo"""
    adjectives = [
        "stunning", "breathtaking", "captivating", "mesmerizing", 
        "vibrant", "serene", "dynamic", "ethereal", "majestic", 
        "intricate", "harmonious", "vivid", "compelling", "otherworldly"
    ]
    
    styles = [
        "photorealistic", "impressionistic", "surreal", "minimalist",
        "detailed", "abstract", "contemporary", "classical", "modern",
        "futuristic", "cinematic", "artistic", "expressive", "refined"
    ]
    
    adjective = random.choice(adjectives)
    style = random.choice(styles)
    
    descriptions = {
        "Abstract Art": f"A {adjective} {style} abstract composition featuring dynamic shapes and bold colors.",
        "Nature Landscapes": f"A {adjective} {style} depiction of natural beauty showcasing pristine wilderness.",
        "Urban Photography": f"A {adjective} {style} urban scene capturing the essence of city life and architecture.",
        "Fantasy Scenes": f"A {adjective} {style} fantasy world filled with magical creatures and mystical landscapes.",
        "Portrait Studies": f"A {adjective} {style} portrait capturing the depth and emotion of the human experience.",
        "Architecture": f"A {adjective} {style} architectural study highlighting design and structural beauty.",
        "Space & Sci-Fi": f"A {adjective} {style} cosmic scene exploring the wonders of space and science fiction.",
        "Animals & Wildlife": f"A {adjective} {style} wildlife composition showcasing the beauty of the animal kingdom.",
        "Still Life": f"A {adjective} {style} arrangement of objects in perfect harmony and composition.",
        "Digital Illustrations": f"A {adjective} {style} digital artwork demonstrating creative imagination and technique."
    }
    
    return descriptions.get(category, f"A {adjective} {style} image in the {category} category.")

def generate_image_metadata(title, category):
    """Generate metadata for an AI image"""
    return {
        "title": title,
        "category": category,
        "description": generate_photo_description(category),
        "price": round(random.uniform(19.99, 199.99), 2),
        "resolution": random.choice(["4K", "5K", "8K", "HD"]),
        "aspect_ratio": random.choice(["16:9", "4:3", "1:1", "3:2"]),
        "tags": [
            category.replace(" ", "-").lower(),
            "ai-generated",
            "digital-art",
            random.choice(["professional", "creative", "artistic", "unique"])
        ],
        "license_options": [
            {"type": "Personal Use", "price": 0, "description": "For personal projects"},
            {"type": "Commercial Use", "price": 49.99, "description": "For commercial projects"},
            {"type": "Extended License", "price": 149.99, "description": "Unlimited usage rights"}
        ],
        "created_date": datetime.now().strftime('%Y-%m-%d'),
        "popularity_score": random.randint(1, 100)
    }

def create_category_pages(output_dir):
    """Create category pages for different image types"""
    os.makedirs(os.path.join(output_dir, "category"), exist_ok=True)
    
    for category in IMAGE_CATEGORIES:
        category_slug = category.lower().replace(" ", "-")
        category_path = os.path.join(output_dir, "category", f"{category_slug}.html")
        
        # Generate some sample images for this category
        sample_images = []
        for i in range(6):
            title = f"{category.replace(' ', '')}Art{i+1}"
            metadata = generate_image_metadata(title, category)
            sample_images.append({
                "title": title,
                "price": metadata["price"],
                "thumbnail": f"../images/thumbnails/{title.lower()}.jpg"
            })
        
        html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{category} - AI-Generated Images | PixelForge Gallery</title>
    <base href="/photo-sales-platform/">
    <meta name="description" content="Browse our collection of {category.lower()} AI-generated images for sale. High-resolution digital art perfect for any project.">
    <link rel="stylesheet" href="../css/style.css">
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-PHOTOSALE1"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', 'G-PHOTOSALE1');
    </script>
</head>
<body>
    <header>
        <div class="container">
            <div class="logo">
                <h1>PixelForge Gallery</h1>
                <p>Premium AI-Generated Visual Content</p>
            </div>
            <div class="header-actions">
                <div class="search-box">
                    <input type="text" placeholder="Search images..." id="searchInput">
                    <button>🔍</button>
                </div>
                <div class="auth-buttons">
                    <a href="login/" class="btn btn-outline">Sign In</a>
                    <a href="register/" class="btn btn-primary">Join Free</a>
                </div>
            </div>
        </div>
    </header>
    
    <nav>
        <div class="container">
            <ul>
                <li><a href="../">Home</a></li>
                {"".join([f'<li><a href="category/{cat.lower().replace(" ", "-")}.html">{cat}</a></li>' for cat in IMAGE_CATEGORIES[:5]])}
                <li><a href="../pricing/">Pricing</a></li>
                <li><a href="../about/">About</a></li>
            </ul>
        </div>
    </nav>
    
    <main>
        <div class="container">
            <div class="category-header">
                <h1>{category}</h1>
                <p>Explore our curated collection of AI-generated {category.lower()} imagery</p>
            </div>
            
            <div class="filters">
                <div class="filter-group">
                    <label>Sort By:</label>
                    <select id="sortOptions">
                        <option value="popular">Most Popular</option>
                        <option value="newest">Newest</option>
                        <option value="price-low">Price: Low to High</option>
                        <option value="price-high">Price: High to Low</option>
                    </select>
                </div>
                
                <div class="filter-group">
                    <label>Resolution:</label>
                    <select id="resolutionFilter">
                        <option value="all">All Resolutions</option>
                        <option value="4k">4K</option>
                        <option value="5k">5K</option>
                        <option value="8k">8K</option>
                    </select>
                </div>
            </div>
            
            <div class="gallery-grid">
                {"".join([f'''
                <div class="gallery-item">
                    <div class="image-container">
                        <img src="{img['thumbnail']}" alt="{img['title']} - AI Generated {category}">
                        <div class="image-overlay">
                            <div class="image-actions">
                                <button class="btn btn-small btn-primary">View Details</button>
                                <button class="btn btn-small btn-secondary">Quick Buy</button>
                            </div>
                        </div>
                    </div>
                    <div class="image-info">
                        <h3>{img['title']}</h3>
                        <div class="price">${img['price']:.2f}</div>
                        <div class="rating">
                            <span class="stars">★★★★★</span>
                            <span class="rating-value">4.8</span>
                        </div>
                    </div>
                </div>''' for img in sample_images])}
            </div>
            
            <div class="pagination">
                <a href="#" class="page-link active">1</a>
                <a href="#" class="page-link">2</a>
                <a href="#" class="page-link">3</a>
                <a href="#" class="page-link next">Next →</a>
            </div>
        </div>
    </main>
    
    <section class="cta-section">
        <div class="container">
            <h2>Ready to elevate your projects?</h2>
            <p>Join thousands of designers, marketers, and creators using our AI-generated images</p>
            <a href="../register/" class="btn btn-large btn-primary">Start Free Trial</a>
        </div>
    </section>
    
    <footer>
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>PixelForge Gallery</h3>
                    <p>Premium AI-generated visual content for creators worldwide.</p>
                    <div class="social-links">
                        <a href="#">Twitter</a>
                        <a href="#">Instagram</a>
                        <a href="#">Pinterest</a>
                    </div>
                </div>
                
                <div class="footer-section">
                    <h4>Categories</h4>
                    <ul>
                        {"".join([f'<li><a href="category/{cat.lower().replace(" ", "-")}.html">{cat}</a></li>' for cat in IMAGE_CATEGORIES[:6]])}
                    </ul>
                </div>
                
                <div class="footer-section">
                    <h4>Company</h4>
                    <ul>
                        <li><a href="../about/">About Us</a></li>
                        <li><a href="../contact/">Contact</a></li>
                        <li><a href="../pricing/">Pricing</a></li>
                        <li><a href="../licenses/">Licenses</a></li>
                    </ul>
                </div>
                
                <div class="footer-section">
                    <h4>Legal</h4>
                    <ul>
                        <li><a href="../terms/">Terms of Service</a></li>
                        <li><a href="../privacy-policy/">Privacy Policy</a></li>
                        <li><a href="../licenses/">Usage Licenses</a></li>
                    </ul>
                </div>
            </div>
            
            <div class="copyright">
                <p>&copy; 2026 PixelForge Gallery. All rights reserved.</p>
            </div>
        </div>
    </footer>
</body>
</html>"""
        
        with open(category_path, 'w', encoding='utf-8') as f:
            f.write(html_content)

def generate_site():
    """Generate the complete photo sales site"""
    output_dir = "_build"
    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(os.path.join(output_dir, "css"), exist_ok=True)
    os.makedirs(os.path.join(output_dir, "js"), exist_ok=True)
    os.makedirs(os.path.join(output_dir, "images", "thumbnails"), exist_ok=True)
    os.makedirs(os.path.join(output_dir, "images", "samples"), exist_ok=True)
    os.makedirs(os.path.join(output_dir, "category"), exist_ok=True)
    
    # Create CSS
    css_content = """/* PixelForge Gallery - Professional Photo Sales Platform */
:root {
  --primary: #6366f1;
  --primary-dark: #4f46e5;
  --secondary: #10b981;
  --accent: #f59e0b;
  --background: #f9fafb;
  --surface: #ffffff;
  --text: #1f2937;
  --text-muted: #6b7280;
  --border: #e5e7eb;
  --shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px -1px rgba(0, 0, 0, 0.1);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
  --radius: 8px;
  --radius-lg: 12px;
  --transition: all 0.2s ease;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
  line-height: 1.6;
  color: var(--text);
  background-color: var(--background);
}

.container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 20px;
}

/* Header Styles */
header {
  background: var(--surface);
  box-shadow: var(--shadow);
  position: sticky;
  top: 0;
  z-index: 100;
  padding: 1rem 0;
}

header .container {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 1rem;
}

.logo h1 {
  font-size: 1.5rem;
  color: var(--primary);
  margin: 0;
}

.logo p {
  font-size: 0.875rem;
  color: var(--text-muted);
  margin: 0.25rem 0 0 0;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 1rem;
  flex-wrap: wrap;
}

.search-box {
  display: flex;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  overflow: hidden;
}

.search-box input {
  padding: 0.5rem 1rem;
  border: none;
  outline: none;
  width: 250px;
}

.search-box button {
  padding: 0.5rem 1rem;
  background: var(--primary);
  color: white;
  border: none;
  cursor: pointer;
}

.auth-buttons {
  display: flex;
  gap: 0.5rem;
}

/* Navigation */
nav {
  background: var(--surface);
  border-bottom: 1px solid var(--border);
  padding: 1rem 0;
}

nav ul {
  display: flex;
  flex-wrap: wrap;
  gap: 1.5rem;
  justify-content: center;
  list-style: none;
}

nav a {
  color: var(--text);
  text-decoration: none;
  padding: 0.5rem 1rem;
  border-radius: var(--radius);
  transition: var(--transition);
  font-weight: 500;
}

nav a:hover {
  background: var(--background);
  color: var(--primary);
}

/* Buttons */
.btn {
  display: inline-block;
  padding: 0.5rem 1rem;
  border-radius: var(--radius);
  text-decoration: none;
  font-weight: 500;
  text-align: center;
  cursor: pointer;
  border: none;
  transition: var(--transition);
}

.btn-primary {
  background: var(--primary);
  color: white;
}

.btn-primary:hover {
  background: var(--primary-dark);
}

.btn-outline {
  background: transparent;
  color: var(--primary);
  border: 1px solid var(--primary);
}

.btn-outline:hover {
  background: var(--primary);
  color: white;
}

.btn-secondary {
  background: var(--secondary);
  color: white;
}

.btn-secondary:hover {
  background: #059669;
}

.btn-small {
  padding: 0.25rem 0.5rem;
  font-size: 0.875rem;
}

.btn-large {
  padding: 1rem 2rem;
  font-size: 1.125rem;
}

/* Hero Section */
.hero {
  background: linear-gradient(135deg, var(--primary), var(--primary-dark));
  color: white;
  padding: 4rem 0;
  text-align: center;
}

.hero h1 {
  font-size: 2.5rem;
  margin-bottom: 1rem;
}

.hero p {
  font-size: 1.25rem;
  max-width: 600px;
  margin: 0 auto 2rem;
  opacity: 0.9;
}

/* Category Header */
.category-header {
  text-align: center;
  margin: 2rem 0 3rem;
}

.category-header h1 {
  font-size: 2.5rem;
  margin-bottom: 0.5rem;
  color: var(--text);
}

.category-header p {
  color: var(--text-muted);
  font-size: 1.125rem;
}

/* Filters */
.filters {
  display: flex;
  justify-content: center;
  gap: 2rem;
  margin-bottom: 2rem;
  flex-wrap: wrap;
}

.filter-group {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.filter-group label {
  font-weight: 500;
  color: var(--text);
}

.filter-group select {
  padding: 0.5rem;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  background: var(--surface);
}

/* Gallery Grid */
.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 2rem;
  margin-bottom: 3rem;
}

.gallery-item {
  background: var(--surface);
  border-radius: var(--radius-lg);
  overflow: hidden;
  box-shadow: var(--shadow);
  transition: var(--transition);
}

.gallery-item:hover {
  transform: translateY(-5px);
  box-shadow: var(--shadow-lg);
}

.image-container {
  position: relative;
  height: 250px;
  overflow: hidden;
}

.image-container img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.image-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.6);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: var(--transition);
}

.gallery-item:hover .image-overlay {
  opacity: 1;
}

.image-actions {
  display: flex;
  gap: 0.5rem;
}

.image-info {
  padding: 1rem;
}

.image-info h3 {
  font-size: 1.1rem;
  margin-bottom: 0.5rem;
  color: var(--text);
}

.price {
  font-size: 1.25rem;
  font-weight: bold;
  color: var(--primary);
  margin-bottom: 0.5rem;
}

.rating {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.stars {
  color: var(--accent);
}

/* Pagination */
.pagination {
  display: flex;
  justify-content: center;
  gap: 0.5rem;
  margin: 3rem 0;
}

.page-link {
  display: inline-block;
  padding: 0.5rem 1rem;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  text-decoration: none;
  color: var(--text);
  transition: var(--transition);
}

.page-link.active, .page-link:hover {
  background: var(--primary);
  color: white;
  border-color: var(--primary);
}

.next {
  padding: 0.5rem 1.5rem;
}

/* CTA Section */
.cta-section {
  background: linear-gradient(135deg, var(--primary), var(--primary-dark));
  color: white;
  padding: 4rem 0;
  text-align: center;
  margin: 4rem 0 0;
}

.cta-section h2 {
  font-size: 2rem;
  margin-bottom: 1rem;
}

.cta-section p {
  font-size: 1.125rem;
  max-width: 600px;
  margin: 0 auto 2rem;
  opacity: 0.9;
}

/* Footer */
footer {
  background: var(--surface);
  border-top: 1px solid var(--border);
  padding: 3rem 0 1rem;
}

.footer-content {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 2rem;
  margin-bottom: 2rem;
}

.footer-section h3, .footer-section h4 {
  margin-bottom: 1rem;
  color: var(--text);
}

.footer-section ul {
  list-style: none;
}

.footer-section ul li {
  margin-bottom: 0.5rem;
}

.footer-section a {
  color: var(--text-muted);
  text-decoration: none;
  transition: var(--transition);
}

.footer-section a:hover {
  color: var(--primary);
}

.copyright {
  text-align: center;
  padding-top: 2rem;
  border-top: 1px solid var(--border);
  color: var(--text-muted);
}

/* Responsive Design */
@media (max-width: 768px) {
  .container {
    padding: 0 15px;
  }
  
  .header-actions {
    order: -1;
    width: 100%;
    justify-content: center;
  }
  
  .hero h1 {
    font-size: 2rem;
  }
  
  .hero p {
    font-size: 1rem;
  }
  
  .gallery-grid {
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
    gap: 1rem;
  }
  
  .filters {
    flex-direction: column;
    align-items: center;
  }
  
  nav ul {
    justify-content: flex-start;
  }
}

@media (max-width: 480px) {
  .gallery-grid {
    grid-template-columns: 1fr;
  }
  
  .search-box input {
    width: 150px;
  }
  
  .auth-buttons {
    display: none;
  }
}
"""
    
    with open(os.path.join(output_dir, "css", "style.css"), 'w', encoding='utf-8') as f:
        f.write(css_content)
    
    # Create JavaScript
    js_content = """
// PixelForge Gallery - Interactive Features
document.addEventListener('DOMContentLoaded', function() {
    // Initialize gallery filters
    const sortSelect = document.getElementById('sortOptions');
    const resolutionSelect = document.getElementById('resolutionFilter');
    
    if(sortSelect) {
        sortSelect.addEventListener('change', function() {
            // Handle sorting logic
            console.log('Sorting by:', this.value);
        });
    }
    
    if(resolutionSelect) {
        resolutionSelect.addEventListener('change', function() {
            // Handle filtering logic
            console.log('Filtering by resolution:', this.value);
        });
    }
    
    // Add quick buy functionality
    const quickBuyButtons = document.querySelectorAll('.btn-secondary');
    quickBuyButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            const item = this.closest('.gallery-item');
            const title = item.querySelector('h3').textContent;
            const price = item.querySelector('.price').textContent;
            alert(`Added to cart: ${title} for ${price}`);
        });
    });
    
    // Track page views
    if (typeof gtag !== 'undefined') {
        gtag('event', 'page_view', {
            page_title: document.title,
            page_location: window.location.href
        });
    }
});

// Shopping cart functionality
const cart = {
    items: [],
    
    addItem(item) {
        this.items.push(item);
        this.updateCartCount();
    },
    
    updateCartCount() {
        const countElement = document.querySelector('.cart-count');
        if(countElement) {
            countElement.textContent = this.items.length;
        }
    }
};
"""
    
    with open(os.path.join(output_dir, "js", "main.js"), 'w', encoding='utf-8') as f:
        f.write(js_content)
    
    # Create category pages
    create_category_pages(output_dir)
    
    # Generate index page with featured images
    featured_images = []
    for i in range(12):
        category = random.choice(IMAGE_CATEGORIES)
        title = f"Featured{category.replace(' ', '')}{i+1}"
        metadata = generate_image_metadata(title, category)
        featured_images.append({
            "title": title,
            "price": metadata["price"],
            "category": category,
            "thumbnail": f"images/thumbnails/{title.lower()}.jpg"
        })
    
    index_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PixelForge Gallery - Premium AI-Generated Images for Sale</title>
    <base href="/photo-sales-platform/">
    <meta name="description" content="Discover and purchase stunning AI-generated images. Perfect for websites, marketing, and creative projects.">
    <link rel="stylesheet" href="css/style.css">
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-PHOTOSALE1"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', 'G-PHOTOSALE1');
    </script>
</head>
<body>
    <header>
        <div class="container">
            <div class="logo">
                <h1>PixelForge Gallery</h1>
                <p>Premium AI-Generated Visual Content</p>
            </div>
            <div class="header-actions">
                <div class="search-box">
                    <input type="text" placeholder="Search images..." id="searchInput">
                    <button>🔍</button>
                </div>
                <div class="auth-buttons">
                    <a href="login/" class="btn btn-outline">Sign In</a>
                    <a href="register/" class="btn btn-primary">Join Free</a>
                </div>
            </div>
        </div>
    </header>
    
    <nav>
        <div class="container">
            <ul>
                <li><a href="./">Home</a></li>
                {"".join([f'<li><a href="category/{cat.lower().replace(" ", "-")}.html">{cat}</a></li>' for cat in IMAGE_CATEGORIES[:5]])}
                <li><a href="pricing/">Pricing</a></li>
                <li><a href="about/">About</a></li>
            </ul>
        </div>
    </nav>
    
    <section class="hero">
        <div class="container">
            <h1>Transform Your Creative Projects</h1>
            <p>Access millions of AI-generated images crafted by cutting-edge algorithms</p>
            <a href="#featured" class="btn btn-large btn-primary">Explore Gallery</a>
        </div>
    </section>
    
    <main>
        <div class="container">
            <section class="features">
                <div class="feature-grid">
                    <div class="feature-card">
                        <h3>🤖 AI-Powered Creation</h3>
                        <p>Every image is uniquely generated using state-of-the-art AI technology</p>
                    </div>
                    <div class="feature-card">
                        <h3>💎 Premium Quality</h3>
                        <p>All images available in 4K, 5K, and 8K resolutions</p>
                    </div>
                    <div class="feature-card">
                        <h3>💰 Commercial Ready</h3>
                        <p>Flexible licensing options for personal and commercial use</p>
                    </div>
                </div>
            </section>
            
            <section id="featured">
                <h2>Featured AI Creations</h2>
                <div class="gallery-grid">
                    {"".join([f'''
                    <div class="gallery-item">
                        <div class="image-container">
                            <img src="{img['thumbnail']}" alt="{img['title']} - AI Generated {img['category']}">
                            <div class="image-overlay">
                                <div class="image-actions">
                                    <a href="images/samples/{img['title'].lower()}_detail.jpg" class="btn btn-small btn-primary">View Details</a>
                                    <button class="btn btn-small btn-secondary">Quick Buy</button>
                                </div>
                            </div>
                        </div>
                        <div class="image-info">
                            <h3>{img['title']}</h3>
                            <div class="category-tag">{img['category']}</div>
                            <div class="price">${img['price']:.2f}</div>
                            <div class="rating">
                                <span class="stars">★★★★★</span>
                                <span class="rating-value">4.8</span>
                            </div>
                        </div>
                    </div>''' for img in featured_images[:9]])}
                </div>
                <div style="text-align: center; margin: 2rem 0;">
                    <a href="#all-categories" class="btn btn-primary">Browse All Categories</a>
                </div>
            </section>
            
            <section id="all-categories" class="categories-section">
                <h2>Explore All Categories</h2>
                <div class="category-grid">
                    {"".join([f'''
                    <a href="category/{cat.lower().replace(" ", "-")}.html" class="category-card">
                        <div class="category-icon">🖼️</div>
                        <h3>{cat}</h3>
                        <p>Explore {cat.lower()} AI creations</p>
                    </a>''' for cat in IMAGE_CATEGORIES])}
                </div>
            </section>
        </div>
    </main>
    
    <section class="cta-section">
        <div class="container">
            <h2>Ready to elevate your projects?</h2>
            <p>Join thousands of designers, marketers, and creators using our AI-generated images</p>
            <a href="register/" class="btn btn-large btn-primary">Start Free Trial</a>
        </div>
    </section>
    
    <footer>
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>PixelForge Gallery</h3>
                    <p>Premium AI-generated visual content for creators worldwide.</p>
                    <div class="social-links">
                        <a href="#">Twitter</a>
                        <a href="#">Instagram</a>
                        <a href="#">Pinterest</a>
                    </div>
                </div>
                
                <div class="footer-section">
                    <h4>Categories</h4>
                    <ul>
                        {"".join([f'<li><a href="category/{cat.lower().replace(" ", "-")}.html">{cat}</a></li>' for cat in IMAGE_CATEGORIES[:6]])}
                    </ul>
                </div>
                
                <div class="footer-section">
                    <h4>Company</h4>
                    <ul>
                        <li><a href="about/">About Us</a></li>
                        <li><a href="contact/">Contact</a></li>
                        <li><a href="pricing/">Pricing</a></li>
                        <li><a href="licenses/">Licenses</a></li>
                    </ul>
                </div>
                
                <div class="footer-section">
                    <h4>Legal</h4>
                    <ul>
                        <li><a href="terms/">Terms of Service</a></li>
                        <li><a href="privacy-policy/">Privacy Policy</a></li>
                        <li><a href="licenses/">Usage Licenses</a></li>
                    </ul>
                </div>
            </div>
            
            <div class="copyright">
                <p>&copy; 2026 PixelForge Gallery. All rights reserved.</p>
            </div>
        </div>
    </footer>
    
    <script src="js/main.js"></script>
</body>
</html>"""
    
    with open(os.path.join(output_dir, "index.html"), 'w', encoding='utf-8') as f:
        f.write(index_content)
    
    # Create additional pages
    pages = ["about", "contact", "pricing", "licenses", "terms", "privacy-policy"]
    for page in pages:
        os.makedirs(os.path.join(output_dir, page), exist_ok=True)
        
        page_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{page.title().replace('-', ' ')} - PixelForge Gallery</title>
    <base href="/photo-sales-platform/">
    <link rel="stylesheet" href="../css/style.css">
</head>
<body>
    <header>
        <div class="container">
            <div class="logo">
                <h1>PixelForge Gallery</h1>
                <p>Premium AI-Generated Visual Content</p>
            </div>
            <div class="header-actions">
                <div class="search-box">
                    <input type="text" placeholder="Search images..." id="searchInput">
                    <button>🔍</button>
                </div>
                <div class="auth-buttons">
                    <a href="../login/" class="btn btn-outline">Sign In</a>
                    <a href="../register/" class="btn btn-primary">Join Free</a>
                </div>
            </div>
        </div>
    </header>
    
    <nav>
        <div class="container">
            <ul>
                <li><a href="../">Home</a></li>
                {"".join([f'<li><a href="../category/{cat.lower().replace(" ", "-")}.html">{cat}</a></li>' for cat in IMAGE_CATEGORIES[:5]])}
                <li><a href="../pricing/">Pricing</a></li>
                <li><a href="../about/">About</a></li>
            </ul>
        </div>
    </nav>
    
    <main>
        <div class="container">
            <h1>{page.title().replace('-', ' ')}</h1>
            <div class="page-content">
                <!-- Content for {page} page would go here -->
                <p>This section is under construction. Please check back soon for more information about {page.replace('-', ' ').replace('policy', 'Policy')}.</p>
            </div>
        </div>
    </main>
    
    <footer>
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>PixelForge Gallery</h3>
                    <p>Premium AI-generated visual content for creators worldwide.</p>
                    <div class="social-links">
                        <a href="#">Twitter</a>
                        <a href="#">Instagram</a>
                        <a href="#">Pinterest</a>
                    </div>
                </div>
                
                <div class="footer-section">
                    <h4>Categories</h4>
                    <ul>
                        {"".join([f'<li><a href="../category/{cat.lower().replace(" ", "-")}.html">{cat}</a></li>' for cat in IMAGE_CATEGORIES[:6]])}
                    </ul>
                </div>
                
                <div class="footer-section">
                    <h4>Company</h4>
                    <ul>
                        <li><a href="../about/">About Us</a></li>
                        <li><a href="../contact/">Contact</a></li>
                        <li><a href="../pricing/">Pricing</a></li>
                        <li><a href="../licenses/">Licenses</a></li>
                    </ul>
                </div>
                
                <div class="footer-section">
                    <h4>Legal</h4>
                    <ul>
                        <li><a href="../terms/">Terms of Service</a></li>
                        <li><a href="../privacy-policy/">Privacy Policy</a></li>
                        <li><a href="../licenses/">Usage Licenses</a></li>
                    </ul>
                </div>
            </div>
            
            <div class="copyright">
                <p>&copy; 2026 PixelForge Gallery. All rights reserved.</p>
            </div>
        </div>
    </footer>
</body>
</html>"""
        
        with open(os.path.join(output_dir, page, "index.html"), 'w', encoding='utf-8') as f:
            f.write(page_content)
    
    # Create sitemap
    sitemap_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
   <url>
      <loc>https://drosser895-eng.github.io/photo-sales-platform/</loc>
      <lastmod>2026-02-02</lastmod>
      <changefreq>daily</changefreq>
      <priority>1.0</priority>
   </url>
   <url>
      <loc>https://drosser895-eng.github.io/photo-sales-platform/category/abstract-art.html</loc>
      <lastmod>2026-02-02</lastmod>
      <changefreq>weekly</changefreq>
      <priority>0.9</priority>
   </url>
   <url>
      <loc>https://drosser895-eng.github.io/photo-sales-platform/category/nature-landscapes.html</loc>
      <lastmod>2026-02-02</lastmod>
      <changefreq>weekly</changefreq>
      <priority>0.9</priority>
   </url>
   <url>
      <loc>https://drosser895-eng.github.io/photo-sales-platform/about/</loc>
      <lastmod>2026-02-02</lastmod>
      <changefreq>monthly</changefreq>
      <priority>0.7</priority>
   </url>
   <url>
      <loc>https://drosser895-eng.github.io/photo-sales-platform/pricing/</loc>
      <lastmod>2026-02-02</lastmod>
      <changefreq>monthly</changefreq>
      <priority>0.8</priority>
   </url>
</urlset>"""
    
    with open(os.path.join(output_dir, "sitemap.xml"), 'w', encoding='utf-8') as f:
        f.write(sitemap_content)
    
    # Create robots.txt
    robots_content = """User-agent: *
Allow: /
Sitemap: https://drosser895-eng.github.io/photo-sales-platform/sitemap.xml"""
    
    with open(os.path.join(output_dir, "robots.txt"), 'w', encoding='utf-8') as f:
        f.write(robots_content)
    
    print("AI Photo Sales Platform generated successfully!")
    print(f"Files created in {output_dir}/ directory")

if __name__ == "__main__":
    generate_site()