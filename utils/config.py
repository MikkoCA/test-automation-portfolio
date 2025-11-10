import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://example.com")
BROWSER = os.getenv("BROWSER", "chrome")

