# Email Service - Central Email Management System

A production-ready FastAPI email service that provides a centralized email sending solution supporting both development (SMTP) and production (ZeptoMail) environments.

## Features

✅ **4 Email Types:**
- **OTP**: One-Time Password for authentication
- **NOTIFICATION**: General app notifications  
- **ADVERT**: Marketing advertisements
- **PAYMENTS**: Payment-related communications

✅ **Dual Email Providers:**
- **SMTP** (Development) - For testing locally
- **ZeptoMail** (Production) - For production email sending

✅ **Smart OTP Generator:**
- Generates OTP without confusing characters (o, 0, l, I, 1)
- Supports numeric and alphanumeric formats

✅ **Beautiful HTML Email Templates:**
- Responsive design
- Customizable templates
- Jinja2 templating engine

## Project Structure

```
notification/
├── .env                          # Environment variables
├── config.py                     # Configuration settings
├── requirements.txt              # Python dependencies
├── main.py                       # FastAPI application
├── services/
│   └── email_service.py         # CENTRAL EMAIL FUNCTION
├── utils/
│   ├── otp_generator.py         # OTP generation
│   └── email_templates.py       # Email templates
└── README.md                    # This file
```

## Installation

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Configure `.env` file:**
```env
# Debug Mode
DEBUG=True  # Set to False for production

# ZeptoMail (Production)
ZEPTOMAIL_API_KEY=your_api_key_here
ZEPTOMAIL_FROM_EMAIL=noreply@yourdomain.com
ZEPTOMAIL_FROM_NAME=Your App

# SMTP (Development)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your_email@gmail.com
SMTP_PASSWORD=your_app_password
SMTP_FROM_EMAIL=noreply@yourdomain.com
SMTP_FROM_NAME=Your App
```

3. **Run the application:**
```bash
python main.py
```

Server will start at `http://localhost:8000`

## Usage

### 1. Send OTP Email

```python
from services.email_service import send_otp_email
from utils.otp_generator import generate_otp

# Generate OTP
otp = generate_otp(length=6, format="numeric")

# Send OTP email
await send_otp_email(
    recipient="user@example.com",
    otp=otp,
    validity_minutes=10,
    user_name="John Doe"
)
```

### 2. Send Notification

```python
from services.email_service import send_notification

await send_notification(
    recipient="user@example.com",
    subject="Welcome to Our App",
    message="<p>Welcome! Your account has been created successfully.</p>",
    user_name="John Doe",
    action_url="https://example.com/dashboard",
    action_text="Go to Dashboard"
)
```

### 3. Send Advertisement

```python
from services.email_service import send_advert

await send_advert(
    recipient="user@example.com",
    title="Special Offer - 50% Off!",
    message="<p>Limited time offer. Get 50% off on all premium features.</p>",
    user_name="John Doe",
    action_url="https://example.com/shop",
    action_text="Shop Now"
)
```

### 4. Send Payment Email

```python
from services.email_service import send_payment_email

await send_payment_email(
    recipient="user@example.com",
    transaction_id="TXN123456",
    amount="$99.99",
    date="2025-12-31",
    status="Success",
    user_name="John Doe",
    message="<p>Thank you for your purchase!</p>"
)
```

## API Endpoints

### Health Check
```
GET /health
```

### Send OTP
```
POST /api/email/otp
Content-Type: application/json

{
    "email": "user@example.com",
    "user_name": "John Doe",
    "validity_minutes": 10
}
```

### Send Notification
```
POST /api/email/notification
Content-Type: application/json

{
    "email": "user@example.com",
    "subject": "Welcome",
    "message": "<p>Welcome message here</p>",
    "user_name": "John Doe",
    "action_url": "https://example.com",
    "action_text": "Click Here"
}
```

### Send Advertisement
```
POST /api/email/advert
Content-Type: application/json

{
    "email": "user@example.com",
    "title": "Special Offer",
    "message": "<p>Offer details</p>",
    "user_name": "John Doe",
    "action_url": "https://example.com",
    "action_text": "Learn More"
}
```

### Send Payment
```
POST /api/email/payment
Content-Type: application/json

{
    "email": "user@example.com",
    "transaction_id": "TXN123",
    "amount": "$99.99",
    "date": "2025-12-31",
    "status": "Success",
    "user_name": "John Doe"
}
```

## Central Email Function

The main `send_email()` function in [services/email_service.py](services/email_service.py):

```python
async def send_email(
    recipient: Union[User, str],
    email_type: EmailType,
    subject: str,
    context: Dict[str, Any],
    **kwargs
) -> bool:
    """
    CENTRAL EMAIL FUNCTION
    
    Automatically selects SMTP (dev) or ZeptoMail (prod) 
    based on DEBUG setting in .env
    """
```

### Accepted Email Types:
- `EmailType.NOTIFICATION` - General notifications
- `EmailType.OTP` - OTP emails
- `EmailType.ADVERT` - Advertisement emails
- `EmailType.PAYMENTS` - Payment emails

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DEBUG` | Debug mode (SMTP) or Production (ZeptoMail) | `True` |
| `ZEPTOMAIL_API_KEY` | ZeptoMail API key | - |
| `ZEPTOMAIL_FROM_EMAIL` | From email address | - |
| `ZEPTOMAIL_FROM_NAME` | From name | - |
| `SMTP_SERVER` | SMTP server address | `smtp.gmail.com` |
| `SMTP_PORT` | SMTP port | `587` |
| `SMTP_USERNAME` | SMTP username | - |
| `SMTP_PASSWORD` | SMTP password | - |
| `SMTP_FROM_EMAIL` | SMTP from email | - |
| `SMTP_FROM_NAME` | SMTP from name | - |

## OTP Generator

The OTP generator excludes confusing characters by default:
- ❌ Excluded: `o`, `0` (zero), `l` (lowercase L), `I` (uppercase I), `1`
- ✅ Only uses: `2-9` (numeric) or alphanumeric without confusing chars

```python
from utils.otp_generator import generate_otp

# Generate numeric OTP
otp = generate_otp(length=6, format="numeric")  # Returns: "234567"

# Generate alphanumeric OTP
otp = generate_otp(length=8, format="alphanumeric")
```

## Development vs Production

### Development (DEBUG=True)
- Uses SMTP for email sending
- Requires Gmail App Password or SMTP credentials
- Useful for testing in development environment

### Production (DEBUG=False)
- Uses ZeptoMail for email sending
- Requires ZeptoMail API key
- Better email deliverability

To switch:
```env
DEBUG=False  # Production mode
```

## Error Handling

All email functions return `bool`:
- `True` - Email sent successfully
- `False` - Email sending failed

Check logs for detailed error messages.

## Integration Example

```python
from fastapi import APIRouter
from services.email_service import send_otp_email, send_notification
from utils.otp_generator import generate_otp

router = APIRouter()

@router.post("/register")
async def register(email: str, name: str):
    # Generate OTP
    otp = generate_otp(6, "numeric")
    
    # Store OTP in database
    # db.store_otp(email, otp)
    
    # Send OTP email
    success = await send_otp_email(
        recipient=email,
        otp=otp,
        user_name=name
    )
    
    if success:
        return {"message": "OTP sent successfully"}
    else:
        return {"error": "Failed to send OTP"}
```

## Testing

Run health check:
```bash
curl http://localhost:8000/health
```

Send test OTP:
```bash
curl -X POST http://localhost:8000/api/email/otp \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","user_name":"Test User"}'
```

## License

MIT License

## Support

For issues or questions, reach out to the development team.

---

**Note**: Remember to set up ZeptoMail credentials with your ris.services account before switching to production mode.
