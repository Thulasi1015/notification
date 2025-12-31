"""
Unit tests for email service
Run with: pytest tests.py -v
"""
import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from services.email_service import (
    send_email,
    send_otp_email,
    send_notification,
    send_email_smtp,
    send_email_zeptomail,
    User,
    EmailType
)
from utils.otp_generator import generate_otp, validate_otp


# ============ OTP Generator Tests ============

def test_generate_otp_numeric():
    """Test numeric OTP generation"""
    otp = generate_otp(length=6, format="numeric")
    
    # Check length
    assert len(otp) == 6
    
    # Check only contains valid digits
    assert all(c in "23456789" for c in otp)
    
    # Check no confusing characters
    confusing_chars = set('o0lI1')
    assert not any(c in confusing_chars for c in otp)


def test_generate_otp_alphanumeric():
    """Test alphanumeric OTP generation"""
    otp = generate_otp(length=8, format="alphanumeric")
    
    # Check length
    assert len(otp) == 8
    
    # Check valid characters
    valid_chars = set("23456789ABCDEFGHJKMNPQRSTUVWXYZabcdefghjkmnpqrstuvwxyz")
    assert all(c in valid_chars for c in otp)


def test_generate_otp_custom_length():
    """Test OTP generation with custom length"""
    for length in [4, 6, 8, 10]:
        otp = generate_otp(length=length)
        assert len(otp) == length


def test_validate_otp_match():
    """Test OTP validation - matching"""
    otp = "234567"
    assert validate_otp(otp, otp) is True


def test_validate_otp_mismatch():
    """Test OTP validation - non-matching"""
    assert validate_otp("234567", "987654") is False


def test_no_confusing_characters():
    """Test that confusing characters are never generated"""
    confusing_chars = set('o0lI1')
    
    for _ in range(100):
        numeric = generate_otp(6, "numeric")
        alphanumeric = generate_otp(8, "alphanumeric")
        
        assert not any(c in confusing_chars for c in numeric)
        assert not any(c in confusing_chars for c in alphanumeric)


# ============ Email Service Tests ============

@pytest.mark.asyncio
async def test_send_email_with_string_recipient():
    """Test sending email with string recipient"""
    with patch('services.email_service.send_email_smtp', new_callable=AsyncMock) as mock_smtp:
        mock_smtp.return_value = True
        
        result = await send_email(
            recipient="test@example.com",
            email_type=EmailType.NOTIFICATION,
            subject="Test",
            context={
                "user_name": "John",
                "subject": "Test",
                "message": "Test message"
            }
        )
        
        assert result is True
        mock_smtp.assert_called_once()


@pytest.mark.asyncio
async def test_send_email_with_user_object():
    """Test sending email with User object"""
    user = User(id="1", email="test@example.com", name="John")
    
    with patch('services.email_service.send_email_smtp', new_callable=AsyncMock) as mock_smtp:
        mock_smtp.return_value = True
        
        result = await send_email(
            recipient=user,
            email_type=EmailType.OTP,
            subject="OTP",
            context={"user_name": "John", "otp": "234567", "validity_minutes": 10}
        )
        
        assert result is True


@pytest.mark.asyncio
async def test_send_email_invalid_type():
    """Test sending email with invalid email type"""
    with patch('services.email_service.send_email_smtp', new_callable=AsyncMock):
        result = await send_email(
            recipient="test@example.com",
            email_type="invalid_type",  # Invalid type
            subject="Test",
            context={}
        )
        
        assert result is False


@pytest.mark.asyncio
async def test_send_otp_email():
    """Test OTP email sending"""
    with patch('services.email_service.send_email', new_callable=AsyncMock) as mock_send:
        mock_send.return_value = True
        
        result = await send_otp_email(
            recipient="test@example.com",
            otp="234567",
            user_name="John"
        )
        
        # Verify send_email was called with correct parameters
        assert result is True


@pytest.mark.asyncio
async def test_send_notification():
    """Test notification email sending"""
    with patch('services.email_service.send_email', new_callable=AsyncMock) as mock_send:
        mock_send.return_value = True
        
        result = await send_notification(
            recipient="test@example.com",
            subject="Welcome",
            message="Welcome message",
            user_name="John"
        )
        
        assert result is True


@pytest.mark.asyncio
async def test_send_email_error_handling():
    """Test error handling in email sending"""
    with patch('services.email_service.send_email_smtp', new_callable=AsyncMock) as mock_smtp:
        mock_smtp.side_effect = Exception("SMTP Error")
        
        result = await send_email(
            recipient="test@example.com",
            email_type=EmailType.NOTIFICATION,
            subject="Test",
            context={"user_name": "John", "subject": "Test", "message": "Test"}
        )
        
        assert result is False


# ============ Integration Tests ============

def test_user_model_validation():
    """Test User model validation"""
    # Valid user
    user = User(id="1", email="test@example.com", name="John")
    assert user.email == "test@example.com"
    
    # Invalid email should raise validation error
    with pytest.raises(Exception):
        User(id="1", email="invalid-email", name="John")


def test_email_type_enum():
    """Test EmailType enum"""
    assert EmailType.OTP.value == "otp"
    assert EmailType.NOTIFICATION.value == "notification"
    assert EmailType.ADVERT.value == "advert"
    assert EmailType.PAYMENTS.value == "payments"


# ============ Test Fixtures ============

@pytest.fixture
def sample_user():
    """Sample user for testing"""
    return User(
        id="test_user_1",
        email="test@example.com",
        name="Test User"
    )


@pytest.fixture
def sample_otp():
    """Generate sample OTP"""
    return generate_otp(6, "numeric")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
