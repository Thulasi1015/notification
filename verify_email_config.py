
import sys
import os

# Add current directory to path
sys.path.append(os.getcwd())

from config import settings

def mask_secret(secret):
    if not secret:
        return "<EMPTY>"
    if len(secret) < 4:
        return "*" * len(secret)
    return secret[:2] + "*" * (len(secret) - 4) + secret[-2:]


    output = []
    output.append("--- Email Configuration Verification ---")
    output.append(f"DEBUG Mode: {settings.DEBUG}")

    output.append("\n[SMTP Configuration]")
    output.append(f"SMTP_SERVER: {settings.SMTP_SERVER}")
    output.append(f"SMTP_PORT: {settings.SMTP_PORT}")
    output.append(f"SMTP_USERNAME: {settings.SMTP_USERNAME}")
    output.append(f"SMTP_PASSWORD: {mask_secret(settings.SMTP_PASSWORD)}")
    output.append(f"SMTP_FROM_EMAIL: {settings.SMTP_FROM_EMAIL}")

    output.append("\n[ZeptoMail Configuration]")
    output.append(f"ZEPTOMAIL_API_KEY: {mask_secret(settings.ZEPTOMAIL_API_KEY)}")
    output.append(f"ZEPTOMAIL_FROM_EMAIL: {settings.ZEPTOMAIL_FROM_EMAIL}")

    output.append("\n[App Configuration]")
    output.append(f"APP_NAME: {settings.APP_NAME}")
    
    with open("verify_output.txt", "w") as f:
        f.write("\n".join(output))

