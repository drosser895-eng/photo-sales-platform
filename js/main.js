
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
