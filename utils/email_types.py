from enum import Enum

class EmailType(str, Enum):
    NOTIFICATION = "notification"
    OTP = "otp"
    ADVERT = "advert"
    PAYMENTS = "payments"
