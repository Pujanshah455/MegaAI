# 📧 Contact Form Setup Guide

## 🎯 Overview
This guide explains how to set up the contact form to send emails to your personal email address (pujanshah1905@gmail.com).

## 🔧 Implementation Details

### 1. Current Setup
The contact form has been updated with:
- Your personal email: **pujanshah1905@gmail.com**
- Your phone number: **+91 9328147383**
- Your location: **Gandhinagar**

### 2. Formspree Integration
To make the contact form actually send emails, we're using Formspree, a free service for static websites.

## 🚀 Setup Instructions

### Step 1: Create a Formspree Account
1. Go to [https://formspree.io](https://formspree.io)
2. Click "Get Started" or "Sign Up"
3. Sign up with your email: **pujanshah1905@gmail.com**

### Step 2: Create a New Form
1. After logging in, click "+ New Form"
2. Give your form a name (e.g., "MegaAI Contact Form")
3. Select "Public" for the form type

### Step 3: Configure Your Form
1. Copy the Form ID (it looks like "x1234567")
2. Update the form action in `enhanced_index.html`:
   ```html
   <!-- Change this line -->
   <form class="contact-form animate-on-scroll" id="contactForm" action="https://formspree.io/f/YOUR_FORM_ID_HERE" method="POST">
   
   <!-- To your actual Form ID -->
   <form class="contact-form animate-on-scroll" id="contactForm" action="https://formspree.io/f/x1234567" method="POST">
   ```

### Step 4: Set Up Email Notifications
1. In your Formspree dashboard, click on your form
2. Go to "Settings" tab
3. Under "Email Notifications", make sure your email (pujanshah1905@gmail.com) is listed
4. Enable notifications if needed

### Step 5: Test the Form
1. Save all changes to your files
2. Open `enhanced_index.html` in your browser
3. Fill out the contact form with test information
4. Submit the form
5. Check your email (pujanshah1905@gmail.com) for the test message

## 📝 Alternative Solutions

If you prefer not to use Formspree, here are alternative approaches:

### Option 1: Email Link
Replace the contact form with a simple email link:
```html
<a href="mailto:pujanshah1905@gmail.com?subject=MegaAI Inquiry" class="btn btn-primary">
    <i class="fas fa-envelope"></i> Send Email
</a>
```

### Option 2: Custom Backend
Create a simple backend service (Node.js, Python Flask, etc.) to handle form submissions.

## ⚙️ Form Details

### Updated Contact Information
- **Email**: pujanshah1905@gmail.com
- **Phone**: +91 9328147383
- **Location**: Gandhinagar

### Form Fields
1. Name (required)
2. Email (required)
3. Message (required)

## 🛡️ Security Notes

1. Formspree provides CSRF protection automatically
2. All data is encrypted in transit
3. Your email address is only used for form submissions
4. Formspree complies with GDPR and other privacy regulations

## 🆘 Troubleshooting

### Common Issues:
1. **Form not sending**: Check that you've updated the Form ID
2. **Emails not received**: Check spam/junk folders
3. **Form validation errors**: Ensure all required fields are filled

### Support Resources:
- Formspree Help Center: https://help.formspree.io/
- Email support: support@formspree.io

## 📅 Implementation Date
December 13, 2025

## ✅ Verification Checklist

- [ ] Contact information updated with your details
- [ ] Formspree account created
- [ ] Form ID configured in HTML
- [ ] Email notifications enabled
- [ ] Form tested successfully
- [ ] Messages arrive at pujanshah1905@gmail.com

## 📞 Contact for Help
If you need assistance with the setup, please reach out to the development team.