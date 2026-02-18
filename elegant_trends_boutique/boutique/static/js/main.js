// Elegant Trends Boutique - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    initializeEventListeners();
    initializeSmoothScroll();
    initializeScrollAnimations();
});

// Initialize event listeners
function initializeEventListeners() {
    // Product inquiry form
    const inquiryForm = document.getElementById('productInquiryForm');
    if (inquiryForm) {
        inquiryForm.addEventListener('submit', handleProductInquiry);
    }

    // Newsletter form
    const newsletterForm = document.getElementById('newsletterForm');
    if (newsletterForm) {
        newsletterForm.addEventListener('submit', handleNewsletterSubmit);
    }

    // Search form
    const searchForm = document.getElementById('searchForm');
    if (searchForm) {
        searchForm.addEventListener('submit', handleSearch);
    }

    // Category filter
    const categoryFilter = document.getElementById('categoryFilter');
    if (categoryFilter) {
        categoryFilter.addEventListener('change', filterProducts);
    }

    // Price filter
    const priceRange = document.getElementById('priceRange');
    if (priceRange) {
        priceRange.addEventListener('input', filterProducts);
    }

    // Sort dropdown
    const sortSelect = document.getElementById('sortSelect');
    if (sortSelect) {
        sortSelect.addEventListener('change', filterProducts);
    }

    // Mobile menu toggle
    const mobileMenuToggle = document.getElementById('mobileMenuToggle');
    if (mobileMenuToggle) {
        mobileMenuToggle.addEventListener('click', toggleMobileMenu);
    }

    // Add to cart buttons (if needed in future)
    const addToCartBtns = document.querySelectorAll('.add-to-cart');
    addToCartBtns.forEach(btn => {
        btn.addEventListener('click', handleAddToCart);
    });
}

// Handle smooth scrolling
function initializeSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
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
}

// Scroll animations
function initializeScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animated');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    // Observe product cards
    document.querySelectorAll('.product-card').forEach(card => {
        observer.observe(card);
    });

    // Observe category cards
    document.querySelectorAll('.category-card').forEach(card => {
        observer.observe(card);
    });

    // Observe testimonial cards
    document.querySelectorAll('.testimonial-card').forEach(card => {
        observer.observe(card);
    });
}

// Handle product inquiry
function handleProductInquiry(e) {
    e.preventDefault();
    const form = e.target;
    const formData = new FormData(form);

    fetch(form.action, {
        method: 'POST',
        body: formData,
        headers: {
            'X-CSRFToken': getCookie('csrftoken')
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showNotification('Thank you! We will get back to you soon.', 'success');
            form.reset();
        } else {
            showNotification('An error occurred. Please try again.', 'error');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('An error occurred. Please try again.', 'error');
    });
}

// Handle newsletter submission
function handleNewsletterSubmit(e) {
    e.preventDefault();
    const form = e.target;
    const email = form.email.value;

    if (!validateEmail(email)) {
        showNotification('Please enter a valid email address.', 'warning');
        return;
    }

    const formData = new FormData(form);
    fetch(form.action, {
        method: 'POST',
        body: formData,
        headers: {
            'X-CSRFToken': getCookie('csrftoken')
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showNotification('Successfully subscribed to our newsletter!', 'success');
            form.reset();
        } else {
            showNotification('You are already subscribed.', 'info');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        form.submit();
    });
}

// Handle search
function handleSearch(e) {
    e.preventDefault();
    const query = e.target.querySelector('input[name="q"]').value;
    if (query.trim()) {
        window.location.href = `/search/?q=${encodeURIComponent(query)}`;
    }
}

// Filter products
function filterProducts() {
    const category = document.getElementById('categoryFilter')?.value || '';
    const priceRange = document.getElementById('priceRange')?.value || '';
    const sort = document.getElementById('sortSelect')?.value || '';

    let url = '/products/?';
    if (category) url += `category=${category}&`;
    if (priceRange) url += `max_price=${priceRange}&`;
    if (sort) url += `sort_by=${sort}`;

    window.location.href = url;
}

// Toggle mobile menu
function toggleMobileMenu() {
    const menu = document.querySelector('.navbar-menu');
    if (menu) {
        menu.classList.toggle('active');
    }
}

// Handle add to cart (placeholder for future e-commerce functionality)
function handleAddToCart(e) {
    e.preventDefault();
    const productName = e.target.dataset.productName || 'Product';
    showNotification(`${productName} added to wishlist! (Coming Soon)`, 'info');
}

// Show notification
function showNotification(message, type = 'info') {
    const messagesContainer = document.querySelector('.messages') || createMessagesContainer();
    const messageDiv = document.createElement('div');
    messageDiv.className = `message alert-${type}`;
    messageDiv.textContent = message;

    messagesContainer.appendChild(messageDiv);

    // Auto-remove after 5 seconds
    setTimeout(() => {
        messageDiv.style.opacity = '0';
        messageDiv.style.transform = 'translateX(400px)';
        setTimeout(() => messageDiv.remove(), 300);
    }, 5000);
}

// Create messages container if it doesn't exist
function createMessagesContainer() {
    const container = document.createElement('div');
    container.className = 'messages';
    document.body.appendChild(container);
    return container;
}

// Validate email
function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

// Get CSRF token from cookies
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Format price
function formatPrice(price) {
    return new Intl.NumberFormat('en-IN', {
        style: 'currency',
        currency: 'INR'
    }).format(price);
}

// Update product display
function updateProductsDisplay(products) {
    const productsContainer = document.getElementById('productsContainer');
    if (!productsContainer) return;

    if (products.length === 0) {
        productsContainer.innerHTML = '<p class="text-center">No products found.</p>';
        return;
    }

    productsContainer.innerHTML = products.map(product => `
        <div class="product-card">
            <div class="product-image">
                <img src="${product.image}" alt="${product.name}">
                ${product.is_new ? '<span class="product-badge new">New</span>' : ''}
                ${product.is_on_sale ? `<span class="product-badge sale">-${product.discount}%</span>` : ''}
            </div>
            <div class="product-info">
                <p class="product-category">${product.category}</p>
                <h3 class="product-name">${product.name}</h3>
                <div class="product-price">
                    ${product.discount_price ? `
                        <span class="original-price">₹${product.price}</span>
                        <span class="current-price">₹${product.discount_price}</span>
                    ` : `
                        <span class="current-price">₹${product.price}</span>
                    `}
                </div>
                <p class="product-description">${product.description.substring(0, 60)}...</p>
                <div class="product-footer">
                    <a href="${product.url}" class="btn btn-primary">View</a>
                    <button class="btn btn-outline add-to-cart" data-product-name="${product.name}">Wishlist</button>
                </div>
            </div>
        </div>
    `).join('');
}

// Initialize WhatsApp button
function initializeWhatsAppButton(phoneNumber) {
    const whatsappBtn = document.getElementById('whatsappBtn');
    if (whatsappBtn) {
        whatsappBtn.href = `https://wa.me/${phoneNumber}?text=Hi%20I'm%20interested%20in%20your%20products`;
        whatsappBtn.target = '_blank';
    }
}

// Initialize Instagram feed (if using a third-party service)
function initializeInstagramFeed() {
    if (window.instgrm) {
        window.instgrm.Embeds.process();
    }
}

// Load more animations on page load
window.addEventListener('load', function() {
    document.body.style.opacity = '1';
    initializeInstagramFeed();
});

// Export functions for external use
window.boutique = {
    showNotification,
    filterProducts,
    formatPrice,
    validateEmail
};
