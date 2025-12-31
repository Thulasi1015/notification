"""
SMTP Configuration for Development
This is a helper module for SMTP setup
"""

# For Gmail:
# 1. Enable 2-factor authentication
# 2. Generate App Password: https://myaccount.google.com/apppasswords
# 3. Use the 16-character password in .env

# For Other Email Providers:
# Gmail: smtp.gmail.com:587
# Outlook: smtp-mail.outlook.com:587
# Yahoo: smtp.mail.yahoo.com:587
# SendGrid: smtp.sendgrid.net:587
# Mailgun: smtp.mailgun.org:587

# Configuration example for .env:
"""
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=xxxx xxxx xxxx xxxx
SMTP_FROM_EMAIL=noreply@yourdomain.com
SMTP_FROM_NAME=Your App Name
"""

# Testing SMTP locally:
import asyncio
import aiosmtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import settings


async def test_smtp_connection():
    """Test SMTP connection"""
    try:
        async with aiosmtplib.SMTP(
            hostname=settings.SMTP_SERVER,
            port=settings.SMTP_PORT,
            use_tls=True
        ) as smtp:
            await smtp.login(settings.SMTP_USERNAME, settings.SMTP_PASSWORD)
            print("✅ SMTP connection successful!")
            return True
    except Exception as e:
        print(f"❌ SMTP connection failed: {e}")
        return False


async def test_send_test_email():
    """Send a test email"""
    try:
        message = MIMEMultipart("alternative")
        message["Subject"] = "Test Email"
        message["From"] = settings.SMTP_FROM_EMAIL
        message["To"] = "test@example.com"
        
        html_part = MIMEText("<h1>Test Email</h1><p>This is a test email.</p>", "html")
        message.attach(html_part)
        
        async with aiosmtplib.SMTP(
            hostname=settings.SMTP_SERVER,
            port=settings.SMTP_PORT,
            use_tls=True
        ) as smtp:
            await smtp.login(settings.SMTP_USERNAME, settings.SMTP_PASSWORD)
            await smtp.send_message(message)
            print("✅ Test email sent successfully!")
            return True
    except Exception as e:
        print(f"❌ Failed to send test email: {e}")
        return False


if __name__ == "__main__":
    print("Testing SMTP Configuration...")
    print("-" * 40)
    
    asyncio.run(test_smtp_connection())
    # Uncomment to test sending:
    # asyncio.run(test_send_test_email())
