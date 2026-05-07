// Authentication Script for MegaAI
// Handles login, registration, and OTP verification

document.addEventListener('DOMContentLoaded', function() {
    // Tab switching functionality
    const authTabs = document.querySelectorAll('.auth-tab');
    const authForms = document.querySelectorAll('.auth-form');
    
    authTabs.forEach(tab => {
        tab.addEventListener('click', () => {
            // Remove active class from all tabs and forms
            authTabs.forEach(t => t.classList.remove('active'));
            authForms.forEach(f => f.classList.remove('active'));
            
            // Add active class to clicked tab
            tab.classList.add('active');
            
            // Show corresponding form
            const tabName = tab.getAttribute('data-tab');
            if (tabName === 'login') {
                document.getElementById('loginForm').classList.add('active');
            } else if (tabName === 'register') {
                document.getElementById('registerForm').classList.add('active');
            }
        });
    });
    
    // Password toggle functionality
    function setupPasswordToggle(inputId, toggleId) {
        const toggle = document.getElementById(toggleId);
        if (toggle) {
            toggle.addEventListener('click', function() {
                const passwordInput = document.getElementById(inputId);
                const icon = this.querySelector('i');
                
                if (passwordInput.type === 'password') {
                    passwordInput.type = 'text';
                    icon.classList.remove('fa-eye');
                    icon.classList.add('fa-eye-slash');
                } else {
                    passwordInput.type = 'password';
                    icon.classList.remove('fa-eye-slash');
                    icon.classList.add('fa-eye');
                }
            });
        }
    }
    
    // Setup password toggles
    setupPasswordToggle('loginPassword', 'toggleLoginPassword');
    setupPasswordToggle('registerPassword', 'toggleRegisterPassword');
    setupPasswordToggle('confirmPassword', 'toggleConfirmPassword');
    
    // Removed OTP Input Handling
    
    // Form submissions
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const username = document.getElementById('loginUsername').value;
            const password = document.getElementById('loginPassword').value;
            
            // Try API first, fall back to localStorage
            fetch('http://localhost:5000/api/auth/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ username, password })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    // Show notification
                    if (typeof showNotification !== 'undefined') {
                        showNotification(data.message || 'Login successful!', 'success');
                    } else {
                        alert(data.message || 'Login successful!');
                    }
                    
                    // Store user info and redirect to enhanced index after a short delay
                    localStorage.setItem('currentUser', JSON.stringify(data.user));
                    setTimeout(() => {
                        window.location.href = 'enhanced_index.html';
                    }, 1500);
                } else {
                    // Show error
                    if (typeof showNotification !== 'undefined') {
                        showNotification(data.error || 'Invalid username or password', 'error');
                    } else {
                        alert(data.error || 'Invalid username or password');
                    }
                }
            })
            .catch(error => {
                console.warn('API login failed, trying localStorage...', error);
                
                // Fallback to localStorage
                const storedUsers = JSON.parse(localStorage.getItem('users') || '[]');
                const user = storedUsers.find(u => u.username === username && u.password === password);
                
                if (user) {
                    // Show notification
                    if (typeof showNotification !== 'undefined') {
                        showNotification('Login successful!', 'success');
                    } else {
                        alert('Login successful!');
                    }
                    
                    // Store user info and redirect to enhanced index after a short delay
                    localStorage.setItem('currentUser', JSON.stringify({
                        username: user.username,
                        email: user.email
                    }));
                    setTimeout(() => {
                        window.location.href = 'enhanced_index.html';
                    }, 1500);
                } else {
                    // Show error
                    if (typeof showNotification !== 'undefined') {
                        showNotification('Invalid username or password', 'error');
                    } else {
                        alert('Invalid username or password');
                    }
                }
            });
        });
    }
    
    const registerForm = document.getElementById('registerForm');
    if (registerForm) {
        registerForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const username = document.getElementById('registerUsername').value;
            const password = document.getElementById('registerPassword').value;
            const confirmPassword = document.getElementById('confirmPassword').value;
            const email = document.getElementById('email').value;
            
            // Validation
            if (password !== confirmPassword) {
                if (typeof showNotification !== 'undefined') {
                    showNotification('Passwords do not match!', 'error');
                } else {
                    alert('Passwords do not match!');
                }
                return;
            }
            
            if (username.length < 3) {
                if (typeof showNotification !== 'undefined') {
                    showNotification('Username must be at least 3 characters!', 'error');
                } else {
                    alert('Username must be at least 3 characters!');
                }
                return;
            }
            
            if (password.length < 6) {
                if (typeof showNotification !== 'undefined') {
                    showNotification('Password must be at least 6 characters!', 'error');
                } else {
                    alert('Password must be at least 6 characters!');
                }
                return;
            }
            
            // Try API first, fall back to localStorage
            fetch('http://localhost:5000/api/auth/register', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ username, password, email })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    // Show notification
                    if (typeof showNotification !== 'undefined') {
                        showNotification(data.message || 'Registration successful! Please log in.', 'success');
                    } else {
                        alert(data.message || 'Registration successful! Please log in.');
                    }
                    
                    // Switch to login tab after a short delay
                    setTimeout(() => {
                        try {
                            // Switch to login tab directly without redirecting
                            const loginTab = document.querySelector('.auth-tab[data-tab="login"]');
                            const registerTab = document.querySelector('.auth-tab[data-tab="register"]');
                            const loginForm = document.getElementById('loginForm');
                            const registerForm = document.getElementById('registerForm');
                            
                            if (loginTab && registerTab && loginForm && registerForm) {
                                // Remove active class from register tab and form
                                registerTab.classList.remove('active');
                                registerForm.classList.remove('active');
                                
                                // Add active class to login tab and form
                                loginTab.classList.add('active');
                                loginForm.classList.add('active');
                                
                                // Clear the registration form
                                registerForm.reset();
                                
                                console.log('Switched to login tab successfully');
                            }
                        } catch (switchError) {
                            console.error('Tab switch error:', switchError);
                            // Fallback: redirect to auth.html
                            window.location = 'auth.html';
                        }
                    }, 1500);
                } else {
                    // Show error
                    if (typeof showNotification !== 'undefined') {
                        showNotification(data.error || 'Registration failed', 'error');
                    } else {
                        alert(data.error || 'Registration failed');
                    }
                }
            })
            .catch(error => {
                console.warn('API registration failed, trying localStorage...', error);
                
                // Fallback to localStorage
                // Check if user already exists
                const storedUsers = JSON.parse(localStorage.getItem('users') || '[]');
                const userExists = storedUsers.some(u => u.username === username);
                
                if (userExists) {
                    if (typeof showNotification !== 'undefined') {
                        showNotification('Username already exists!', 'error');
                    } else {
                        alert('Username already exists!');
                    }
                    return;
                }
                
                // Save new user to localStorage
                const newUser = {
                    username: username,
                    password: password,
                    email: email,
                    createdAt: new Date().toISOString()
                };
                
                storedUsers.push(newUser);
                localStorage.setItem('users', JSON.stringify(storedUsers));
                
                // Show success notification
                if (typeof showNotification !== 'undefined') {
                    showNotification('Registration successful! Please log in.', 'success');
                } else {
                    alert('Registration successful! Please log in.');
                }
                
                // Switch to login tab after a short delay
                setTimeout(() => {
                    try {
                        // Switch to login tab directly without redirecting
                        const loginTab = document.querySelector('.auth-tab[data-tab="login"]');
                        const registerTab = document.querySelector('.auth-tab[data-tab="register"]');
                        const loginForm = document.getElementById('loginForm');
                        const registerForm = document.getElementById('registerForm');
                        
                        if (loginTab && registerTab && loginForm && registerForm) {
                            // Remove active class from register tab and form
                            registerTab.classList.remove('active');
                            registerForm.classList.remove('active');
                            
                            // Add active class to login tab and form
                            loginTab.classList.add('active');
                            loginForm.classList.add('active');
                            
                            // Clear the registration form
                            registerForm.reset();
                            
                            console.log('Switched to login tab successfully');
                        }
                    } catch (switchError) {
                        console.error('Tab switch error:', switchError);
                        // Fallback: redirect to auth.html
                        window.location = 'auth.html';
                    }
                }, 1500);
            });
        });
    }
    
    // Removed OTP form handling
    
    // Removed Resend OTP functionality
    
    // Initialize particles like in the main page
    createParticles();
});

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