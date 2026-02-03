from dotenv import load_dotenv
import os

load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY')

ACCESS_TOKEN_LIFETIME = 90
REFRESH_TOKEN_LIFETIME = 7
ALGORITHM = "HS256"