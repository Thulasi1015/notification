"""
OTP Generator utility
Generates OTP without confusing characters (o, 0, l, I, 1)
"""
import random
import string
from typing import Literal

def generate_otp(
    length: int = 6,
    format: Literal["numeric", "alphanumeric"] = "numeric"
) -> str:
    """
    Generate a secure OTP without confusing characters.
    
    Excluded characters:
    - o (letter o)
    - 0 (zero)
    - l (lowercase L)
    - I (uppercase I)
    - 1 (number one)
    
    Args:
        length: Length of OTP (default: 6)
        format: "numeric" or "alphanumeric" (default: numeric)
    
    Returns:
        Generated OTP string
    
    Examples:
        >>> otp = generate_otp(6, "numeric")
        >>> len(otp)
        6
        >>> all(c in "23456789" for c in otp)
        True
    """
    
    if format == "numeric":
        # Use only numbers without 0 and 1
        charset = "23456789"
    else:
        # Use alphanumeric without confusing characters
        charset = "23456789ABCDEFGHJKMNPQRSTUVWXYZabcdefghjkmnpqrstuvwxyz"
    
    otp = "".join(random.choice(charset) for _ in range(length))
    return otp


def validate_otp(otp: str, expected_otp: str) -> bool:
    """
    Validate OTP against expected value.
    
    Args:
        otp: User-provided OTP
        expected_otp: Server-stored OTP
    
    Returns:
        True if OTP matches, False otherwise
    """
    return otp == expected_otp
