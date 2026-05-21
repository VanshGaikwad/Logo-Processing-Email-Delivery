import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    SENDER_EMAIL = os.getenv("SENDER_EMAIL")

    SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")

    RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL")

    UPLOAD_FOLDER = "uploads"

    OUTPUT_FOLDER = "outputs"

    MAX_CONTENT_LENGTH = 5 * 1024 * 1024

    ALLOWED_EXTENSIONS = {
        "png",
        "jpg",
        "jpeg"
    }