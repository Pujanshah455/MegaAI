# Email Setup Guide for MegaAI Authentication

This guide explains how to configure email functionality for the OTP (One-Time Password) system in MegaAI.

## Prerequisites

1. A Gmail account (or another email provider)
2. Access to your email account settings

## Gmail Setup (Recommended)

### Step 1: Enable 2-Factor Authentication
1. Go to your Google Account settings
2. Navigate to Security
3. Enable 2-Step Verification

### Step 2: Generate App Password
1. In your Google Account, go to Security
2. Scroll down to "Signing in to Google"
3. Click on "App passwords"
4. Select "Mail" as the app and "Other" as the device
5. Click "Generate"
6. Copy the 16-character password (this is your `sender_password`)

## Configuration

### Update Email Settings in `api_server.py`

Open `api_server.py` and update the EMAIL_CONFIG section:

```python
# Email Configuration
EMAIL_CONFIG = {
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'sender_email': 'your_email@gmail.com',        # Your Gmail address
    'sender_password': 'your_app_password',       # The 16-character app password
    'use_tls': True
}
```

### Example Configuration:
```python
# Email Configuration
EMAIL_CONFIG = {
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'sender_email': 'megai.noreply@gmail.com',
    'sender_password': 'abcd efgh ijkl mnop',     # App password with spaces
    'use_tls': True
}
```

## Other Email Providers

### Outlook/Hotmail
```python
EMAIL_CONFIG = {
    'smtp_server': 'smtp-mail.outlook.com',
    'smtp_port': 587,
    'sender_email': 'your_email@outlook.com',
    'sender_password': 'your_password',
    'use_tls': True
}
```

### Yahoo Mail
```python
EMAIL_CONFIG = {
    'smtp_server': 'smtp.mail.yahoo.com',
    'smtp_port': 587,
    'sender_email': 'your_email@yahoo.com',
    'sender_password': 'your_app_password',
    'use_tls': True
}
```

## Testing the Setup

1. Start the API server:
   ```
   python api_server.py
   ```

2. Open `auth.html` in your browser

3. Try registering a new account with a real email address

4. Check your inbox for the OTP email

## Troubleshooting

### Common Issues:

1. **Authentication Error**: Make sure you're using an App Password, not your regular password

2. **Connection Timeout**: Check your firewall settings and internet connection

3. **SMTP Error**: Verify the SMTP settings for your email provider

4. **Email Not Received**: Check your spam/junk folder

### Error Messages:

- `"SMTPAuthenticationError"`: Incorrect email or password
- `"SMTPConnectError"`: Network/firewall issue
- `"SMTPRecipientsRefused"`: Invalid recipient email address

## Security Notes

1. Never commit your email credentials to version control
2. In production, use environment variables for sensitive data:
   ```python
   import os
   EMAIL_CONFIG = {
       'smtp_server': os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
       'smtp_port': int(os.getenv('SMTP_PORT', 587)),
       'sender_email': os.getenv('SENDER_EMAIL'),
       'sender_password': os.getenv('SENDER_PASSWORD'),
       'use_tls': os.getenv('USE_TLS', 'True').lower() == 'true'
   }
   ```

3. Consider using a dedicated email service like SendGrid or Amazon SES for production

## Production Considerations

1. Use a database instead of in-memory storage for OTPs
2. Implement rate limiting to prevent abuse
3. Add logging for security monitoring
4. Use HTTPS in production
5. Implement proper user account storage with password hashing