import os
from dotenv import load_dotenv

load_dotenv(override=True)

BASE_URL = os.getenv("BASE_URL")
BROWSER = os.getenv("BROWSER")

LOGIN_PAGE_TITLE = os.getenv("LOGIN_PAGE_TITLE")
MANAGER_PAGE_TITLE = os.getenv("MANAGER_PAGE_TITLE")
