import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./sqlite.db")
    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", "./uploads")
    OUTPUT_DIR: str = os.getenv("OUTPUT_DIR", "./outputs")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev_secret_key_change_me")
    
    # Create directories if not exist
    @classmethod
    def ensure_directories(cls):
        os.makedirs(cls.UPLOAD_DIR, exist_ok=True)
        os.makedirs(f"{cls.UPLOAD_DIR}/extracted", exist_ok=True)
        os.makedirs(f"{cls.OUTPUT_DIR}/refactored_code", exist_ok=True)
        os.makedirs(f"{cls.OUTPUT_DIR}/test_files", exist_ok=True)
        os.makedirs(f"{cls.OUTPUT_DIR}/reports", exist_ok=True)
    
settings = Settings()
settings.ensure_directories()