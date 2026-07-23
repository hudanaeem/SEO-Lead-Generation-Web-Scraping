import os
from dotenv import load_dotenv

load_dotenv()

BASE_HTML = os.getenv("BASE_HTML")

OUTPUT_FOLDER = os.getenv("OUTPUT_FOLDER")

LOG_FOLDER = os.getenv("LOG_FOLDER")