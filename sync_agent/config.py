import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

API_BASE_URL = os.getenv(
    "API_BASE_URL", "http://127.0.0.1:8000"
).rstrip("/")

DEVICE_ID = os.getenv("DEVICE_ID")
DEVICE_TOKEN = os.getenv("DEVICE_TOKEN")

HDD_PATH = os.getenv("HDD_PATH", "D:/HybridNAS")

HEARTBEAT_INTERVAL = int(
    os.getenv("HEARTBEAT_INTERVAL", "30")
)

if not DEVICE_ID or not DEVICE_TOKEN:
    raise RuntimeError("Device credentials are missing")

if HEARTBEAT_INTERVAL <= 0:
    raise RuntimeError("Invalid heartbeat interval")