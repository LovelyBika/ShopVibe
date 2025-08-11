// Modern E-Commerce Portal JavaScript

// Toast Notification System
class Toast {
    constructor() {
        this.createToastContainer();
    }

    createToastContainer() {
        const container = document.createElement('div');
        container.id = 'toast-container';
        container.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            z-index: 1000;
            display: flex;
            flex-direction: column;
            gap: 10px;
        `;
        document.body.appendChild(container);
    }

    show(message, type = 'info', duration = 3000) {
        const toast = document.createElement('div');
        const colors = {
            success: '#27ae60',
            error: '#e74c3c',
            warning: '#f39c12',
            info: '#3498db'
        };

        toast.style.cssText = `
            background: white;
            color: #333;
            padding: 1rem 1.5rem;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            border-left: 4px solid ${colors[type]};
            transform: translateX(100%);
            transition: transform 0.3s ease;
            max-width: 300px;
            font-weight: 500;
        `;
        toast.textContent = message;

        const container = document.getElementById('toast-container');
        container.appendChild(toast);

        // Animate in
        setTimeout(() => {
            toast.style.transform = 'translateX(0)';
        }, 100);

        // Auto remove
        setTimeout(() => {
            toast.style.transform = 'translateX(100%)';
            setTimeout(() => {
                container.removeChild(toast);
            }, 300);
        }, duration);
    }
}

// Search Functionality
class BookSearch {
    constructor() {
        this.initializeSearch();
    }

    initializeSearch() {
        const searchInput = document.getElementById('book-search');
        if (searchInput) {
            searchInput.addEventListener('input', this.debounce(this.handleSearch.bind(this), 300));
        }
    }

    debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    handleSearch(event) {
        const query = event.target.value.toLowerCase();
        const bookCards = document.querySelectorAll('.book-card');
        
        bookCards.forEach(card => {
            const title = card.querySelector('.book-title').textContent.toLowerCase();
            const author = card.querySelector('.book-author').textContent.toLowerCase();
            
            if (title.includes(query) || author.includes(query)) {
                card.style.display = 'block';
                card.style.animation = 'fadeIn 0.5s ease';
            } else {
                card.style.display = 'none';
            }
        });
    }
}

// Cart Animation
class CartAnimation {
    static addToCart(button) {
        const originalText = button.textContent;
        button.innerHTML = '<span class="loading"></span> Adding...';
        button.disabled = true;

        setTimeout(() => {
            button.textContent = 'Added!';
            button.style.background = 'linear-gradient(135deg, #27ae60, #229954)';
            
            setTimeout(() => {
                button.textContent = originalText;
                button.style.background = '';
                button.disabled = false;
            }, 1000);
        }, 500);
    }
}

// Lazy Loading for Images
class LazyLoader {
    constructor() {
        this.initializeLazyLoading();
    }

    initializeLazyLoading() {
        const images = document.querySelectorAll('img[data-src]');
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.classList.remove('lazy');
                    imageObserver.unobserve(img);
                }
            });
        });

        images.forEach(img => imageObserver.observe(img));
    }
}

// Book Details Modal
class BookModal {
    constructor() {
        this.initializeModals();
    }

    initializeModals() {
        const detailButtons = document.querySelectorAll('.btn-details');
        detailButtons.forEach(button => {
            button.addEventListener('click', (e) => {
                e.preventDefault();
                this.showBookDetails(button.dataset.bookId);
            });
        });
    }

    showBookDetails(bookId) {
        // Fetch book details via AJAX
        fetch(`/api/book/${bookId}/`)
            .then(response => response.json())
            .then(data => {
                this.createModal(data);
            })
            .catch(error => {
                console.error('Error fetching book details:', error);
                toast.show('Error loading book details', 'error');
            });
    }

    createModal(bookData) {
        const modal = document.createElement('div');
        modal.className = 'modal-overlay';
        modal.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.5);
            display: flex;
            justify-content: center;
            align-items: center;
            z-index: 1000;
            opacity: 0;
            transition: opacity 0.3s ease;
        `;

        modal.innerHTML = `
            <div class="modal-modern" style="max-width: 600px; width: 90%; max-height: 80vh; overflow-y: auto;">
                <div class="modal-header-modern">
                    <h3>${bookData.book_name}</h3>
                    <button class="close-btn" style="background: none; border: none; color: white; font-size: 1.5rem; position: absolute; right: 1rem; top: 1rem; cursor: pointer;">&times;</button>
                </div>
                <div style="padding: 2rem;">
                    <div class="row">
                        <div class="col-md-4">
                            <img src="${bookData.book_image}" alt="${bookData.book_name}" style="width: 100%; border-radius: 8px;">
                        </div>
                        <div class="col-md-8">
                            <h4>${bookData.author_name}</h4>
                            <p class="book-price">Rs. ${bookData.book_price}</p>
                            <p>${bookData.book_description}</p>
                            <button class="btn-modern btn-primary-modern" onclick="addToCart(${bookData.id})">Add to Cart</button>
                        </div>
                    </div>
                </div>
            </div>
        `;

        document.body.appendChild(modal);
        setTimeout(() => modal.style.opacity = '1', 10);

        // Close modal
        modal.addEventListener('click', (e) => {
            if (e.target === modal || e.target.classList.contains('close-btn')) {
                modal.style.opacity = '0';
                setTimeout(() => document.body.removeChild(modal), 300);
            }
        });
    }
}

// Price Filter
class PriceFilter {
    constructor() {
        this.initializeFilter();
    }

    initializeFilter() {
        const priceRange = document.getElementById('price-range');
        if (priceRange) {
            priceRange.addEventListener('input', this.handlePriceFilter.bind(this));
        }
    }

    handlePriceFilter(event) {
        const maxPrice = parseInt(event.target.value);
        const bookCards = document.querySelectorAll('.book-card');
        
        bookCards.forEach(card => {
            const price = parseInt(card.querySelector('.book-price').textContent.match(/\d+/)[0]);
            if (price <= maxPrice) {
                card.style.display = 'block';
            } else {
                card.style.display = 'none';
            }
        });

        // Update price display
        const priceDisplay = document.getElementById('price-display');
        if (priceDisplay) {
            priceDisplay.textContent = `Rs. ${maxPrice}`;
        }
    }
}

// Wishlist Functionality
class Wishlist {
    constructor() {
        this.wishlist = JSON.parse(localStorage.getItem('wishlist')) || [];
        this.initializeWishlist();
    }

    initializeWishlist() {
        const wishlistButtons = document.querySelectorAll('.btn-wishlist');
        wishlistButtons.forEach(button => {
            button.addEventListener('click', (e) => {
                e.preventDefault();
                const bookId = button.dataset.bookId;
                this.toggleWishlist(bookId, button);
            });
        });
    }

    toggleWishlist(bookId, button) {
        const index = this.wishlist.indexOf(bookId);
        if (index > -1) {
            this.wishlist.splice(index, 1);
            button.innerHTML = '<i class="far fa-heart"></i>';
            toast.show('Removed from wishlist', 'info');
        } else {
            this.wishlist.push(bookId);
            button.innerHTML = '<i class="fas fa-heart"></i>';
            toast.show('Added to wishlist', 'success');
        }
        localStorage.setItem('wishlist', JSON.stringify(this.wishlist));
    }
}

// Initialize all components when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Initialize toast system
    window.toast = new Toast();
    
    // Initialize search
    new BookSearch();
    
    // Initialize lazy loading
    new LazyLoader();
    
    // Initialize book modals
    new BookModal();
    
    // Initialize price filter
    new PriceFilter();
    
    // Initialize wishlist
    new Wishlist();
    
    // Add smooth scrolling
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
    
    // Add loading states to forms
    document.querySelectorAll('form').forEach(form => {
        form.addEventListener('submit', function() {
            const submitBtn = this.querySelector('input[type="submit"], button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<span class="loading"></span> Processing...';
            }
        });
    });
});

// Global functions for use in templates
window.addToCart = function(bookId) {
    fetch(`/add/${bookId}/`, {
        method: 'POST',
        headers: {
            'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value,
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            toast.show('Book added to cart!', 'success');
            // Update cart count if it exists
            const cartCount = document.getElementById('cart-count');
            if (cartCount) {
                cartCount.textContent = parseInt(cartCount.textContent || 0) + 1;
            }
        } else {
            toast.show('Error adding book to cart', 'error');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        toast.show('Error adding book to cart', 'error');
    });
};

// Add CSS animations
const style = document.createElement('style');
style.textContent = `
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .book-card {
        animation: fadeIn 0.5s ease;
    }
    
    .lazy {
        opacity: 0;
        transition: opacity 0.3s;
    }
    
    .lazy.loaded {
        opacity: 1;
    }
`;
document.head.appendChild(style); 