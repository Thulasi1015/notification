import smtplib
import asyncio
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Union, Dict, Any

from config import settings
from utils.email_types import EmailType
from utils.email_templates import render_template


async def _send_smtp(to_email: str, subject: str, html: str) -> bool:
    msg = MIMEMultipart()
    msg["From"] = settings.SMTP_FROM_EMAIL
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.attach(MIMEText(html, "html"))

    loop = asyncio.get_event_loop()

    def send():
        with smtplib.SMTP(settings.SMTP_SERVER, settings.SMTP_PORT) as smtp:
            smtp.starttls()
            smtp.login(settings.SMTP_USERNAME, settings.SMTP_PASSWORD)
            smtp.send_message(msg)

    await loop.run_in_executor(None, send)
    return True


def _send_zeptomail(to_email: str, subject: str, html: str) -> bool:
    response = requests.post(
        settings.ZEPTOMAIL_API_URL,
        headers={
            "Authorization": f"Zoho-enczapikey {settings.ZEPTOMAIL_API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "from": {"address": settings.ZEPTOMAIL_FROM_EMAIL},
            "to": [{"email_address": {"address": to_email}}],
            "subject": subject,
            "htmlbody": html,
        },
        timeout=10,
    )
    response.raise_for_status()
    return True


async def send_email(
    *,
    recipient: str,
    email_type: EmailType,
    subject: str,
    context: Dict[str, Any],
) -> bool:
    context.setdefault("app_name", settings.APP_NAME)
    html = render_template(email_type, **context)

    if settings.DEBUG:
        return await _send_smtp(recipient, subject, html)
    else:
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(
            None, _send_zeptomail, recipient, subject, html
        )
