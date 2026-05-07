// ============================================
// ENHANCED TOOL LAUNCH FUNCTIONALITY
// ============================================

// Tool URLs mapping
const TOOL_URLS = {
    'health': 'http://localhost:8501',
    'finance': 'http://localhost:8510',  // Updated: Finance Advisor Streamlit app
    'stock': 'http://localhost:8503',
    'spam': 'http://localhost:8504',
    'resume': 'http://localhost:8505',
    'image': 'http://localhost:8506',
    'astro': 'http://localhost:8507',
    'chatbot': 'http://localhost:8508',
    'sentiment': 'http://localhost:8509',
    'api': 'http://localhost:5000'
};

// Initialize module card click handlers
function initializeModuleCards() {
    const moduleCards = document.querySelectorAll('.module-card');
    
    // Check if user is authenticated
    const currentUser = localStorage.getItem('currentUser');
    
    moduleCards.forEach((card, index) => {
        // Make cards clickable
        card.style.cursor = 'pointer';
        card.setAttribute('role', 'button');
        card.setAttribute('tabindex', '0');
        
        // Add staggered animation delay
        card.style.animationDelay = `${index * 0.1}s`;
        
        // Add tool ID based on card content
        const title = card.querySelector('h3');
        if (title) {
            const titleText = title.textContent.trim();
            let toolId = null;
            
            if (titleText.includes('Health Assistant')) toolId = 'health';
            else if (titleText.includes('Finance Advisor')) toolId = 'finance';
            else if (titleText.includes('Stock Price')) toolId = 'stock';
            else if (titleText.includes('Spam Detection')) toolId = 'spam';
            else if (titleText.includes('Resume Screening')) toolId = 'resume';
            else if (titleText.includes('Image Caption')) toolId = 'image';
            else if (titleText.includes('Astro-AI Kundli')) toolId = 'astro';
            else if (titleText.includes('AI Chatbot')) toolId = 'chatbot';
            else if (titleText.includes('Sentiment Analysis')) toolId = 'sentiment';

            
            if (toolId) {
                card.setAttribute('data-tool-id', toolId);
                
                // Add lock overlay for unauthenticated users
                if (!currentUser) {
                    // Create lock overlay
                    const lockOverlay = document.createElement('div');
                    lockOverlay.className = 'lock-overlay';
                    lockOverlay.style.position = 'absolute';
                    lockOverlay.style.top = '10px';
                    lockOverlay.style.right = '10px';
                    lockOverlay.style.fontSize = '24px';
                    lockOverlay.style.zIndex = '10';
                    lockOverlay.style.color = 'var(--primary-color, #6366f1)';
                    lockOverlay.style.backgroundColor = 'rgba(0, 0, 0, 0.5)';
                    lockOverlay.style.borderRadius = '50%';
                    lockOverlay.style.width = '36px';
                    lockOverlay.style.height = '36px';
                    lockOverlay.style.display = 'flex';
                    lockOverlay.style.alignItems = 'center';
                    lockOverlay.style.justifyContent = 'center';
                    lockOverlay.title = 'Login required to access this module';
                    lockOverlay.innerHTML = '🔒';
                    
                    // Position the card relatively if not already
                    if (getComputedStyle(card).position === 'static') {
                        card.style.position = 'relative';
                    }
                    
                    card.appendChild(lockOverlay);
                    
                    // Add reduced opacity for visual indication
                    card.style.opacity = '0.7';
                }
                
                // Add click event
                card.addEventListener('click', () => {
                    launchTool(toolId, titleText);
                });
                
                // Add keyboard support
                card.addEventListener('keypress', (e) => {
                    if (e.key === 'Enter' || e.key === ' ') {
                        e.preventDefault();
                        launchTool(toolId, titleText);
                    }
                });
                
                // Add hover effect hint
                const existingText = card.querySelector('p').textContent;
                let launchText = currentUser ? '🚀 Click to launch' : '🔐 Login to access';
                card.querySelector('p').innerHTML = existingText + '<br><small style="color: ' + (currentUser ? '#667eea' : '#ef4444') + '; margin-top: 10px; display: inline-block; font-weight: 600;">' + launchText + '</small>';
            }
        }
        
        // Add 3D tilt effect
        addTiltEffect(card);
    });
}

// Add 3D tilt effect to cards
function addTiltEffect(element) {
    element.addEventListener('mousemove', (e) => {
        const rect = element.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        
        const centerX = rect.width / 2;
        const centerY = rect.height / 2;
        
        const rotateY = ((x - centerX) / centerX) * 5;
        const rotateX = ((centerY - y) / centerY) * 5;
        
        element.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale3d(1.02, 1.02, 1.02)`;
    });
    
    element.addEventListener('mouseleave', () => {
        element.style.transform = 'perspective(1000px) rotateX(0) rotateY(0) scale3d(1, 1, 1)';
    });
}

// Launch tool function
function launchTool(toolId, toolName) {
    // Check if user is authenticated
    const currentUser = localStorage.getItem('currentUser');
    
    if (!currentUser) {
        // Show login required message
        if (confirm('Login required: You need to log in first to access the AI models. Would you like to go to the login page?')) {
            window.location.href = 'login.html';
        }
        return;
    }
    
    const url = TOOL_URLS[toolId];
    
    if (!url) {
        showNotification(`Tool "${toolName}" is not configured yet.`, 'error');
        return;
    }
    
    // For HTML files, open in the same window
    if (url.endsWith('.html')) {
        window.location.href = url;
    } else {
        // Show loading state
        showNotification(`Launching ${toolName}...`, 'info');
        
        // Add slight delay for better UX
        setTimeout(() => {
            // For web apps (Streamlit, Flask), open in new tab
            const newWindow = window.open(url, '_blank');
            
            if (!newWindow) {
                // If popup blocked or server not running, show helpful message
                let helpMessage = `Unable to open ${toolName}. The server might not be running.\n\n`;
                
                if (toolId === 'finance') {
                    helpMessage += `Finance Advisor server is not running.\n\n`;
                    helpMessage += `To start Finance Advisor:\n`;
                    helpMessage += `Option 1 (Recommended): Run "launch_megaai.bat" to start ALL tools\n`;
                    helpMessage += `Option 2: Run "python launch_finance_advisor.py" for Finance Advisor only\n\n`;
                    helpMessage += `After starting, wait for "Local URL: http://localhost:8510"\n`;
                    helpMessage += `Then click this card again.\n\n`;
                    helpMessage += `Click OK to copy URL to clipboard.`;
                } else {
                    helpMessage += `Make sure you've started the launcher script.\n\n`;
                    helpMessage += `Run: python launch_all_tools.py\n\n`;
                    helpMessage += `Click OK to copy the URL to clipboard.`;
                }
                
                if (confirm(helpMessage)) {
                    navigator.clipboard.writeText(url).then(() => {
                        showNotification(`URL copied: ${url}`, 'success');
                    }).catch(() => {
                        alert(`URL: ${url}`);
                    });
                }
            } else {
                // Show success notification
                showNotification(`${toolName} launched successfully!`, 'success');
            }
        }, 800);
    }
}

// Initialize on DOM load
document.addEventListener('DOMContentLoaded', () => {
    initializeModuleCards();
    initializeAnimations();
    setupScrollAnimations();
});

// ============================================
// ENHANCED NAVIGATION SCROLL EFFECT
// ============================================

const navbar = document.getElementById('navbar');
const navLinks = document.querySelectorAll('.nav-link');

window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
    
    // Update active navigation link
    updateActiveNavLink();
    
    // Trigger scroll animations
    triggerScrollAnimations();
});

// ============================================
// ENHANCED HAMBURGER MENU TOGGLE
// ============================================

const hamburger = document.getElementById('hamburger');
const navMenu = document.getElementById('navMenu');

hamburger.addEventListener('click', () => {
    navMenu.classList.toggle('active');
    hamburger.classList.toggle('active');
    
    // Animate hamburger icon
    const spans = hamburger.querySelectorAll('span');
    spans[0].style.transform = navMenu.classList.contains('active') 
        ? 'rotate(45deg) translate(5px, 5px)' 
        : 'none';
    spans[1].style.opacity = navMenu.classList.contains('active') ? '0' : '1';
    spans[2].style.transform = navMenu.classList.contains('active') 
        ? 'rotate(-45deg) translate(7px, -6px)' 
        : 'none';
});

// Close menu when clicking nav links
navLinks.forEach(link => {
    link.addEventListener('click', () => {
        navMenu.classList.remove('active');
        hamburger.classList.remove('active');
        const spans = hamburger.querySelectorAll('span');
        spans[0].style.transform = 'none';
        spans[1].style.opacity = '1';
        spans[2].style.transform = 'none';
    });
});

// ============================================
// ENHANCED SMOOTH SCROLL
// ============================================

navLinks.forEach(link => {
    link.addEventListener('click', (e) => {
        const targetId = link.getAttribute('href');
        
        // Only prevent default for anchor links (internal page navigation)
        if (targetId.startsWith('#')) {
            e.preventDefault();
            const targetSection = document.querySelector(targetId);
            
            if (targetSection) {
                const offsetTop = targetSection.offsetTop - 70;
                window.scrollTo({
                    top: offsetTop,
                    behavior: 'smooth'
                });
            }
        }
        // For external links like auth.html, allow default behavior
    });
});

// ============================================
// ENHANCED ACTIVE NAV LINK ON SCROLL
// ============================================

function updateActiveNavLink() {
    const sections = document.querySelectorAll('section[id]');
    const scrollPos = window.scrollY + 100;
    
    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionHeight = section.offsetHeight;
        const sectionId = section.getAttribute('id');
        
        if (scrollPos >= sectionTop && scrollPos < sectionTop + sectionHeight) {
            navLinks.forEach(link => {
                link.classList.remove('active');
                if (link.getAttribute('href') === `#${sectionId}`) {
                    link.classList.add('active');
                }
            });
        }
    });
}

// ============================================
// ENHANCED ANIMATIONS
// ============================================

function initializeAnimations() {
    // Add floating animation to hero cards
    const floatingCards = document.querySelectorAll('.floating-card');
    floatingCards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.5}s`;
    });
    
    // Add particle animation
    createParticles();
    
    // Add typing effect to hero title
    const heroTitle = document.querySelector('.hero-title');
    if (heroTitle) {
        const text = heroTitle.textContent;
        heroTitle.textContent = '';
        typeWriter(heroTitle, text, 0);
    }
}

// Typing effect
function typeWriter(element, text, i) {
    if (i < text.length) {
        element.textContent += text.charAt(i);
        i++;
        setTimeout(() => typeWriter(element, text, i), 50);
    }
}

// Create animated particles
function createParticles() {
    const particleContainer = document.querySelector('.animated-bg');
    if (!particleContainer) return;
    
    // Clear existing particles
    particleContainer.innerHTML = '';
    
    // Create new particles
    for (let i = 0; i < 8; i++) {
        const particle = document.createElement('div');
        particle.classList.add('particle');
        
        // Random properties
        const size = Math.random() * 10 + 2;
        const posX = Math.random() * 100;
        const posY = Math.random() * 100;
        const delay = Math.random() * 5;
        const duration = Math.random() * 10 + 15;
        
        particle.style.width = `${size}px`;
        particle.style.height = `${size}px`;
        particle.style.left = `${posX}%`;
        particle.style.top = `${posY}%`;
        particle.style.animationDelay = `${delay}s`;
        particle.style.animationDuration = `${duration}s`;
        
        // Random color
        const colors = ['#6366f1', '#8b5cf6', '#ec4899', '#06b6d4'];
        const randomColor = colors[Math.floor(Math.random() * colors.length)];
        particle.style.background = randomColor;
        particle.style.boxShadow = `0 0 15px ${randomColor}`;
        
        particleContainer.appendChild(particle);
    }
}

// ============================================
// SCROLL ANIMATIONS
// ============================================

function setupScrollAnimations() {
    const animateElements = document.querySelectorAll('.animate-on-scroll, .stagger-animation');
    
    animateElements.forEach(element => {
        element.classList.add('animate-on-scroll');
    });
    
    triggerScrollAnimations();
}

function triggerScrollAnimations() {
    const animateElements = document.querySelectorAll('.animate-on-scroll:not(.visible)');
    
    animateElements.forEach(element => {
        const elementTop = element.getBoundingClientRect().top;
        const elementVisible = 150;
        
        if (elementTop < window.innerHeight - elementVisible) {
            element.classList.add('visible');
        }
    });
}

// ============================================
// MODULE FILTERING
// ============================================

document.addEventListener('DOMContentLoaded', () => {
    const filterButtons = document.querySelectorAll('.filter-btn');
    const moduleCards = document.querySelectorAll('.module-card');
    
    filterButtons.forEach(button => {
        button.addEventListener('click', () => {
            // Remove active class from all buttons
            filterButtons.forEach(btn => btn.classList.remove('active'));
            
            // Add active class to clicked button
            button.classList.add('active');
            
            const filter = button.getAttribute('data-filter');
            
            // Filter modules
            moduleCards.forEach(card => {
                if (filter === 'all' || card.getAttribute('data-category') === filter) {
                    card.style.display = 'flex';
                    // Add animation
                    card.style.opacity = '0';
                    card.style.transform = 'translateY(20px)';
                    
                    setTimeout(() => {
                        card.style.transition = 'all 0.5s ease';
                        card.style.opacity = '1';
                        card.style.transform = 'translateY(0)';
                    }, 50);
                } else {
                    card.style.display = 'none';
                }
            });
        });
    });
});

// ============================================
// ENHANCED NOTIFICATIONS
// ============================================

function showNotification(message, type = 'info') {
    // Remove existing notifications
    const existingNotification = document.querySelector('.notification');
    if (existingNotification) {
        existingNotification.remove();
    }
    
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <div class="notification-content">
            <span class="notification-message">${message}</span>
            <button class="notification-close">&times;</button>
        </div>
    `;
    
    // Add styles
    const style = document.createElement('style');
    style.textContent = `
        .notification {
            position: fixed;
            top: 20px;
            right: 20px;
            z-index: 9999;
            padding: 15px 20px;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.3);
            animation: slideInRight 0.3s ease, fadeOut 0.5s ease 2.5s forwards;
            max-width: 400px;
            backdrop-filter: blur(10px);
        }
        
        .notification-info {
            background: rgba(99, 102, 241, 0.2);
            border: 1px solid rgba(99, 102, 241, 0.3);
            color: #c7d2fe;
        }
        
        .notification-success {
            background: rgba(16, 185, 129, 0.2);
            border: 1px solid rgba(16, 185, 129, 0.3);
            color: #a7f3d0;
        }
        
        .notification-error {
            background: rgba(239, 68, 68, 0.2);
            border: 1px solid rgba(239, 68, 68, 0.3);
            color: #fecaca;
        }
        
        .notification-content {
            display: flex;
            align-items: center;
            justify-content: space-between;
        }
        
        .notification-message {
            margin-right: 15px;
            font-weight: 500;
        }
        
        .notification-close {
            background: none;
            border: none;
            color: inherit;
            font-size: 1.5rem;
            cursor: pointer;
            padding: 0;
            width: 24px;
            height: 24px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 50%;
            transition: background 0.2s;
        }
        
        .notification-close:hover {
            background: rgba(255, 255, 255, 0.1);
        }
        
        @keyframes slideInRight {
            from {
                transform: translateX(100%);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }
        
        @keyframes fadeOut {
            from {
                opacity: 1;
                transform: translateX(0);
            }
            to {
                opacity: 0;
                transform: translateX(100%);
            }
        }
    `;
    
    document.head.appendChild(style);
    document.body.appendChild(notification);
    
    // Add close functionality
    const closeButton = notification.querySelector('.notification-close');
    closeButton.addEventListener('click', () => {
        notification.style.animation = 'fadeOut 0.3s ease forwards';
        setTimeout(() => {
            notification.remove();
        }, 300);
    });
    
    // Auto-remove after 3 seconds
    setTimeout(() => {
        if (notification.parentNode) {
            notification.style.animation = 'fadeOut 0.5s ease forwards';
            setTimeout(() => {
                notification.remove();
            }, 500);
        }
    }, 3000);
}

// ============================================
// CONTACT FORM HANDLING
// ============================================

document.addEventListener('DOMContentLoaded', () => {
    const contactForm = document.getElementById('contactForm');
    
    if (contactForm) {
        contactForm.addEventListener('submit', (e) => {
            // Don't prevent default for Formspree to work properly
            // e.preventDefault();
            
            // Show loading state
            const submitButton = contactForm.querySelector('button[type="submit"]');
            const originalText = submitButton.textContent;
            submitButton.innerHTML = '<div class="loading-spinner"></div>';
            submitButton.disabled = true;
            
            // Show notification that form is being submitted
            showNotification('Sending your message...', 'info');
            
            // After form submission, reset and show success
            setTimeout(() => {
                showNotification('Message sent successfully! We\'ll get back to you soon at pujanshah1905@gmail.com', 'success');
                contactForm.reset();
                submitButton.innerHTML = originalText;
                submitButton.disabled = false;
            }, 2000);
        });
    }
});

// ============================================
// THEME TOGGLE (LIGHT/DARK MODE)
// ============================================

function toggleTheme() {
    const body = document.body;
    const isDark = body.classList.contains('dark-theme');
    
    if (isDark) {
        body.classList.remove('dark-theme');
        localStorage.setItem('theme', 'light');
    } else {
        body.classList.add('dark-theme');
        localStorage.setItem('theme', 'dark');
    }
}

// Initialize theme
document.addEventListener('DOMContentLoaded', () => {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'dark') {
        document.body.classList.add('dark-theme');
    }
    
    // Initialize performance optimizations
    lazyLoadImages();
    monitorPerformance();
    preloadCriticalResources();
    
    // Initialize other components
    setupScrollAnimations();
    initializeContactForm();
    initializeDarkModeToggle();
});

// ============================================
// PERFORMANCE OPTIMIZATIONS
// ============================================

// Lazy loading for images
function lazyLoadImages() {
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

// Debounce function for scroll events
function debounce(func, wait) {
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

// Throttle scroll events
const throttledScroll = debounce(() => {
    triggerScrollAnimations();
    updateActiveNavLink();
}, 100);

// Performance monitoring
function monitorPerformance() {
    if ('performance' in window) {
        window.addEventListener('load', () => {
            setTimeout(() => {
                const perfData = performance.getEntriesByType('navigation')[0];
                console.log('Page Load Time:', perfData.loadEventEnd - perfData.loadEventStart, 'ms');
                console.log('DOM Content Loaded:', perfData.domContentLoadedEventEnd - perfData.domContentLoadedEventStart, 'ms');
            }, 0);
        });
    }
}

// Resource preloading
function preloadCriticalResources() {
    const resources = [
        'styles.css',
        'api-connector.js'
    ];
    
    resources.forEach(resource => {
        const link = document.createElement('link');
        link.rel = 'prefetch';
        link.href = resource;
        document.head.appendChild(link);
    });
}

window.addEventListener('scroll', throttledScroll);

// ============================================
// WINDOW RESIZE HANDLING
// ============================================

window.addEventListener('resize', debounce(() => {
    // Recalculate animations on resize
    setupScrollAnimations();
    
    // Reset mobile menu if needed
    if (window.innerWidth > 768) {
        navMenu.classList.remove('active');
        hamburger.classList.remove('active');
    }
}, 250));

// ============================================
// ERROR HANDLING
// ============================================

window.addEventListener('error', (e) => {
    console.error('Global error:', e.error);
    // Don't show notification for every error to avoid spam
});