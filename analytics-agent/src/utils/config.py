from pathlib import Path
import os

class Config:
    BASE_DIR = Path(__file__).resolve().parent.parent
    DATABASE_URL = os.getenv("DATABASE_URL", "mysql://user:password@localhost/dbname")
    DYNAMODB_TABLE = os.getenv("DYNAMODB_TABLE", "your_dynamodb_table_name")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    CHARTS_DIR = os.path.join(BASE_DIR, "charts")
    TEMP_DIR = os.path.join(BASE_DIR, "temp")
    
    @staticmethod
    def init_app(app):
        pass  # Additional app initialization can be done here if needed.