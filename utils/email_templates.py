"""
Email templates for different email types
"""
from enum import Enum
from typing import Any
from jinja2 import Template


class EmailType(str, Enum):
    """Acceptable email types for the email service"""
    NOTIFICATION = "notification"
    OTP = "otp"
    ADVERT = "advert"
    PAYMENTS = "payments"


# Email Templates with Jinja2 support
TEMPLATES = {

    # ================= OTP EMAIL =================
    EmailType.OTP: Template("""
        <html>
            <head>
                <style>
                    body { font-family: Arial, sans-serif; background-color: #f4f4f4; }
                    .container { max-width: 600px; margin: 0 auto; background-color: white; padding: 20px; border-radius: 5px; }
                    .header { text-align: center; color: #333; }
                    .otp-box { background-color: #f0f0f0; padding: 15px; text-align: center; border-radius: 5px; margin: 20px 0; }
                    .otp-code { font-size: 32px; font-weight: bold; color: #007bff; letter-spacing: 5px; }
                    .system-note { font-size: 12px; color: #888; margin-top: 10px; }
                    .footer { text-align: center; color: #999; font-size: 12px; margin-top: 20px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h2>Verify Your Account</h2>
                    </div>

                    <p>Hello {{ user_name }},</p>
                    <p>Your One-Time Password (OTP) is:</p>

                    <div class="otp-box">
                        <div class="otp-code">{{ otp }}</div>
                    </div>

                    <p>This OTP is valid for <strong>{{ validity_minutes }} minutes</strong>.</p>
                    <p>If you didn't request this, please ignore this email.</p>

                    <p class="system-note">
                        This is an automated message. Please do not reply.
                    </p>

                    <div class="footer">
                        <p>&copy; {{ app_name }}. All rights reserved.</p>
                    </div>
                </div>
            </body>
        </html>
    """),

    # ================= NOTIFICATION EMAIL =================
    EmailType.NOTIFICATION: Template("""
        <html>
            <head>
                <style>
                    body { font-family: Arial, sans-serif; background-color: #f4f4f4; }
                    .container { max-width: 600px; margin: 0 auto; background-color: white; padding: 20px; border-radius: 5px; }
                    .header { text-align: center; color: #333; }
                    .content { margin: 20px 0; }
                    .button { display: inline-block; background-color: #007bff; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; margin-top: 15px; }
                    .system-note { font-size: 12px; color: #888; margin-top: 10px; }
                    .footer { text-align: center; color: #999; font-size: 12px; margin-top: 20px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h2>{{ subject }}</h2>
                    </div>

                    <div class="content">
                        <p>Hello {{ user_name }},</p>
                        {{ message }}

                        {% if action_url %}
                            <p>
                                <a href="{{ action_url }}" class="button">
                                    {{ action_text }}
                                </a>
                            </p>
                        {% endif %}
                    </div>

                    <p class="system-note">
                        This is an automated message. Please do not reply.
                    </p>

                    <div class="footer">
                        <p>&copy; {{ app_name }}. All rights reserved.</p>
                    </div>
                </div>
            </body>
        </html>
    """),

    # ================= ADVERTISEMENT EMAIL =================
    EmailType.ADVERT: Template("""
        <html>
            <head>
                <style>
                    body { font-family: Arial, sans-serif; background-color: #f4f4f4; }
                    .container { max-width: 600px; margin: 0 auto; background-color: white; padding: 20px; border-radius: 5px; }
                    .banner { background-color: #007bff; color: white; padding: 15px; text-align: center; border-radius: 5px; }
                    .content { margin: 20px 0; }
                    .button { display: inline-block; background-color: #28a745; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; margin-top: 15px; }
                    .system-note { font-size: 12px; color: #888; margin-top: 10px; }
                    .footer { text-align: center; color: #999; font-size: 12px; margin-top: 20px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="banner">
                        <h2>{{ title }}</h2>
                    </div>

                    <div class="content">
                        <p>Hello {{ user_name }},</p>
                        {{ message }}

                        {% if action_url %}
                            <p>
                                <a href="{{ action_url }}" class="button">
                                    {{ action_text }}
                                </a>
                            </p>
                        {% endif %}
                    </div>

                    <p class="system-note">
                        This is an automated message. Please do not reply.
                    </p>

                    <div class="footer">
                        <p>&copy; {{ app_name }}. All rights reserved.</p>
                    </div>
                </div>
            </body>
        </html>
    """),

    # ================= PAYMENT EMAIL =================
    EmailType.PAYMENTS: Template("""
        <html>
            <head>
                <style>
                    body { font-family: Arial, sans-serif; background-color: #f4f4f4; }
                    .container { max-width: 600px; margin: 0 auto; background-color: white; padding: 20px; border-radius: 5px; }
                    .header { text-align: center; color: #333; }
                    .payment-box { background-color: #f0f0f0; padding: 15px; border-radius: 5px; margin: 20px 0; }
                    .payment-row { display: flex; justify-content: space-between; padding: 5px 0; }
                    .system-note { font-size: 12px; color: #888; margin-top: 10px; }
                    .footer { text-align: center; color: #999; font-size: 12px; margin-top: 20px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h2>Payment {{ status }}</h2>
                    </div>

                    <p>Hello {{ user_name }},</p>

                    <div class="payment-box">
                        <div class="payment-row"><strong>Transaction ID:</strong> <span>{{ transaction_id }}</span></div>
                        <div class="payment-row"><strong>Amount:</strong> <span>{{ amount }}</span></div>
                        <div class="payment-row"><strong>Date:</strong> <span>{{ date }}</span></div>
                        <div class="payment-row"><strong>Status:</strong> <span>{{ status }}</span></div>
                    </div>

                    {{ message }}

                    <p class="system-note">
                        This is an automated message. Please do not reply.
                    </p>

                    <div class="footer">
                        <p>&copy; {{ app_name }}. All rights reserved.</p>
                    </div>
                </div>
            </body>
        </html>
    """)
}


def render_template(email_type: EmailType, **context: Any) -> str:
    """
    Render email template with provided context.
    """
    template = TEMPLATES.get(email_type)
    if not template:
        raise ValueError(f"Unknown email type: {email_type}")

    return template.render(**context)
