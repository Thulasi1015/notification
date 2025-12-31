from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    # Mode
    DEBUG: bool = True

    # ZeptoMail
    ZEPTOMAIL_API_KEY: str = Field("", alias="ZEPTOMAIL_API_KEY")
    ZEPTOMAIL_FROM_EMAIL: str = Field("", alias="ZEPTOMAIL_FROM_EMAIL")
    ZEPTOMAIL_API_URL: str = Field("", alias="ZEPTO_API_URL")

    # SMTP
    SMTP_USERNAME: str = Field("", alias="MAIL_USERNAME")
    SMTP_PASSWORD: str = Field("", alias="MAIL_PASSWORD")
    SMTP_FROM_EMAIL: str = Field("", alias="MAIL_FROM")
    SMTP_PORT: int = Field(587, alias="MAIL_PORT")
    SMTP_SERVER: str = Field("", alias="MAIL_SERVER")

    # App
    APP_NAME: str = Field("", alias="APP_NAME")
    APP_URL: str = Field("", alias="APP_URL")

    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore"


settings = Settings()
