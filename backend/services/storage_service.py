from pathlib import Path
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/drive.file"
]

BASE_DIR = Path(__file__).resolve().parents[2]
TOKEN_PATH = BASE_DIR / "secrets" / "token.json"


def get_drive_service():

    if not TOKEN_PATH.exists():
        raise FileNotFoundError("Google Drive token not found.")

    credentials = Credentials.from_authorized_user_file(
        str(TOKEN_PATH),
        SCOPES
    )

    if credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())

        TOKEN_PATH.write_text(
            credentials.to_json(),
            encoding="utf-8"
        )

    if not credentials.valid:
        raise RuntimeError("Google Drive credentials are invalid.")

    return build(
        "drive",
        "v3",
        credentials=credentials,
        cache_discovery=False
    )