import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Production-ready configuration"""
    SECRET_KEY = os.getenv('SECRET_KEY')
    DEBUG = True
    
    # MySQL Database
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = False  # Set True only for debugging SQL queries