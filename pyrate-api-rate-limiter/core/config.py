
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


class Config:

    # Application Secret Key
    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "development-secret-key"
    )

    # Database Configuration
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///pyrate.db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Redis Configuration
    REDIS_URL = os.getenv(
        "REDIS_URL",
        "redis://localhost:6379/0"
    )

    # Default Rate Limit
    DEFAULT_RATE_LIMIT = 100
    DEFAULT_RATE_WINDOW = 60
