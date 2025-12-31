from fastapi import FastAPI
from services.email_service import send_email
from utils.email_templates import EmailType
from utils.otp_generator import generate_otp

app = FastAPI(title="Central Email Service")


# -------------------------
# OTP EMAIL
# -------------------------
@app.post("/send-otp")
async def send_otp(email: str):
    otp = generate_otp()

    await send_email(
        recipient=email,
        email_type=EmailType.OTP,
        subject="OTP Verification",
        context={
            "user_name": "User",
            "otp": otp,
            "validity_minutes": 10,
        },
    )

    return {"message": "OTP sent successfully"}


# -------------------------
# NOTIFICATION EMAIL
# -------------------------
@app.post("/send-notification")
async def send_notification(
    email: str,
    subject: str,
    message: str,
):
    await send_email(
        recipient=email,
        email_type=EmailType.NOTIFICATION,
        subject=subject,
        context={
            "user_name": "User",
            "subject": subject,
            "message": f"<p>{message}</p>",
            "action_url": None,
            "action_text": None,
        },
    )

    return {"message": "Notification sent successfully"}


# -------------------------
# ADVERTISEMENT EMAIL
# -------------------------
@app.post("/send-advert")
async def send_advert(
    email: str,
    title: str,
    message: str,
    action_url: str | None = None,
    action_text: str = "Learn More",
):
    await send_email(
        recipient=email,
        email_type=EmailType.ADVERT,
        subject=title,
        context={
            "user_name": "User",
            "title": title,
            "message": f"<p>{message}</p>",
            "action_url": action_url,
            "action_text": action_text,
        },
    )

    return {"message": "Advertisement sent successfully"}


# -------------------------
# PAYMENT EMAIL
# -------------------------
@app.post("/send-payment")
async def send_payment(
    email: str,
    transaction_id: str,
    amount: str,
    date: str,
    status: str,
    message: str = "",
):
    await send_email(
        recipient=email,
        email_type=EmailType.PAYMENTS,
        subject=f"Payment {status}",
        context={
            "user_name": "User",
            "transaction_id": transaction_id,
            "amount": amount,
            "date": date,
            "status": status,
            "message": f"<p>{message}</p>",
        },
    )

    return {"message": "Payment email sent successfully"}
