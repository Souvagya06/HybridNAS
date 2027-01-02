import io
from googleapiclient.http import (
    MediaIoBaseUpload,
    MediaIoBaseDownload
)
from backend.services.storage_service import get_drive_service

service = get_drive_service()

content = b"HybridNAS Google Drive integration test."
file_id = None

try:
    # 1. Upload file
    media = MediaIoBaseUpload(
        io.BytesIO(content),
        mimetype="text/plain",
        resumable=True
    )

    uploaded_file = service.files().create(
        body={"name": "hybridnas_test.txt"},
        media_body=media,
        fields="id, name, size"
    ).execute()

    file_id = uploaded_file["id"]

    print("UPLOAD SUCCESS")
    print(uploaded_file)

    # 2. List files
    result = service.files().list(
        q="trashed = false",
        fields="files(id, name, size)",
        pageSize=100
    ).execute()

    print("\nLIST SUCCESS")
    print(result.get("files", []))

    # 3. Download file
    request = service.files().get_media(
        fileId=file_id
    )

    buffer = io.BytesIO()
    downloader = MediaIoBaseDownload(buffer, request)

    done = False

    while not done:
        status, done = downloader.next_chunk()

    downloaded_content = buffer.getvalue()

    assert downloaded_content == content, "Content mismatch!"

    print("\nDOWNLOAD SUCCESS")
    print(downloaded_content.decode())

finally:
    # 4. Delete only the file created by this test
    if file_id:
        service.files().delete(
            fileId=file_id
        ).execute()

        print("\nDELETE SUCCESS")