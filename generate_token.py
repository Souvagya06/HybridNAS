from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = [
    "https://www.googleapis.com/auth/drive.file"
]

BASE_DIR = Path(__file__).resolve().parent
CREDENTIALS_PATH = BASE_DIR / "secrets" / "credentials.json"
TOKEN_PATH = BASE_DIR / "secrets" / "token.json"

flow = InstalledAppFlow.from_client_secrets_file(
    str(CREDENTIALS_PATH),
    SCOPES
)

credentials = flow.run_local_server(
    port=0,
    access_type="offline",
    prompt="consent"
)

TOKEN_PATH.write_text(
    credentials.to_json(),
    encoding="utf-8"
)

print("Google Drive authorization successful!")
print("OAuth token saved to secrets/token.json")