
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get the main project directory
BASE_DIR = Path(__file__).resolve().parent


class Config:

    # Application security key
    SECRET_KEY = os.getenv("SECRET_KEY")

    # Database location
    SQLALCHEMY_DATABASE_URI = (
        f"sqlite:///{BASE_DIR / 'instance' / 'stocksense.db'}"
    )

    # Disable unnecessary modification tracking
    SQLALCHEMY_TRACK_MODIFICATIONS = False
