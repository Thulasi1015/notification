"""
Example usage of the email service
Shows how to use the central email function in your project
"""
import asyncio
from services.email_service import (
    send_email,
    send_otp_email,
    send_notification,
    send_advert,
    send_payment_email,
    EmailType,
    User
)
from utils.otp_generator import generate_otp
from pydantic import EmailStr


# Example 1: Send OTP to email string
async def example_send_otp_basic():
    """Send OTP email to user email"""
    print("\n--- Example 1: Send OTP to Email String ---")
    
    otp = generate_otp(length=6, format="numeric")
    success = await send_otp_email(
        recipient="user@example.com",
        otp=otp,
        validity_minutes=10,
        user_name="John Doe"
    )
    
    print(f"OTP: {otp}")
    print(f"Email sent: {success}")


# Example 2: Send OTP to User object
async def example_send_otp_user_object():
    """Send OTP email to User object"""
    print("\n--- Example 2: Send OTP to User Object ---")
    
    user = User(
        id="user123",
        email="john@example.com",
        name="John Doe"
    )
    
    otp = generate_otp(6, "numeric")
    success = await send_otp_email(
        recipient=user,
        otp=otp,
        validity_minutes=15,
        user_name=user.name
    )
    
    print(f"Sent OTP to: {user.email}")
    print(f"Success: {success}")


# Example 3: Send notification with action button
async def example_send_notification():
    """Send notification email with call-to-action"""
    print("\n--- Example 3: Send Notification ---")
    
    success = await send_notification(
        recipient="user@example.com",
        subject="Account Created Successfully",
        message="<p>Welcome to our platform! Your account has been activated.</p>",
        user_name="Jane Smith",
        action_url="https://example.com/dashboard",
        action_text="Go to Dashboard"
    )
    
    print(f"Notification sent: {success}")


# Example 4: Send advertisement
async def example_send_advert():
    """Send promotional advertisement email"""
    print("\n--- Example 4: Send Advertisement ---")
    
    success = await send_advert(
        recipient="user@example.com",
        title="🎉 50% Off Special Offer!",
        message="<p>Limited time offer on premium features. Don't miss out!</p>",
        user_name="John Doe",
        action_url="https://example.com/shop",
        action_text="Shop Now"
    )
    
    print(f"Advertisement sent: {success}")


# Example 5: Send payment confirmation
async def example_send_payment():
    """Send payment confirmation email"""
    print("\n--- Example 5: Send Payment Confirmation ---")
    
    success = await send_payment_email(
        recipient="user@example.com",
        transaction_id="TXN-2025-001234",
        amount="$99.99",
        date="2025-12-31",
        status="Success",
        user_name="John Doe",
        message="<p>Thank you for your purchase! Your order has been confirmed.</p>"
    )
    
    print(f"Payment email sent: {success}")


# Example 6: Using central send_email function directly
async def example_custom_email():
    """Use the central send_email function for custom emails"""
    print("\n--- Example 6: Custom Email ---")
    
    success = await send_email(
        recipient="user@example.com",
        email_type=EmailType.NOTIFICATION,
        subject="Custom Message",
        context={
            "user_name": "John Doe",
            "subject": "Custom Title",
            "message": "<p>This is a custom message sent using the central function.</p>",
            "action_url": "https://example.com",
            "action_text": "Click Here"
        }
    )
    
    print(f"Custom email sent: {success}")


# Example 7: Demonstrate OTP generation variants
def example_otp_generation():
    """Show different OTP generation options"""
    print("\n--- Example 7: OTP Generation Variants ---")
    
    # Numeric OTP (6 digits)
    numeric_otp = generate_otp(length=6, format="numeric")
    print(f"Numeric OTP (6 digits): {numeric_otp}")
    
    # Numeric OTP (8 digits)
    numeric_long = generate_otp(length=8, format="numeric")
    print(f"Numeric OTP (8 digits): {numeric_long}")
    
    # Alphanumeric OTP (8 characters)
    alphanumeric = generate_otp(length=8, format="alphanumeric")
    print(f"Alphanumeric OTP: {alphanumeric}")
    
    # Verify all don't contain confusing characters
    confusing_chars = set('o0lI1')
    for otp in [numeric_otp, numeric_long, alphanumeric]:
        has_confusing = any(c in confusing_chars for c in otp)
        print(f"  {otp} - Has confusing chars: {has_confusing}")


# Example 8: Batch sending (multiple users)
async def example_batch_send():
    """Send emails to multiple users"""
    print("\n--- Example 8: Batch Send ---")
    
    users = [
        ("user1@example.com", "User One"),
        ("user2@example.com", "User Two"),
        ("user3@example.com", "User Three"),
    ]
    
    for email, name in users:
        otp = generate_otp(6, "numeric")
        success = await send_otp_email(
            recipient=email,
            otp=otp,
            user_name=name
        )
        print(f"  Sent to {name}: {success}")


# Main execution
async def main():
    """Run all examples"""
    print("=" * 60)
    print("EMAIL SERVICE - USAGE EXAMPLES")
    print("=" * 60)
    
    # Run examples
    await example_send_otp_basic()
    await example_send_otp_user_object()
    await example_send_notification()
    await example_send_advert()
    await example_send_payment()
    await example_custom_email()
    example_otp_generation()
    await example_batch_send()
    
    print("\n" + "=" * 60)
    print("All examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
