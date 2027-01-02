from backend.services.storage_service import get_drive_service
from backend.database import supabase
from fastapi import HTTPException
from fastapi import FastAPI
from backend.routes.auth_routes import router as auth_router
from backend.routes.device_routes import router as device_router

app = FastAPI(
    title="HybridNAS",
    description="Hybrid Cloud NAS with Automatic Storage Offloading",
    version="1.0.0"
)
app.include_router(auth_router)
app.include_router(device_router)

@app.get("/")
def root():
    return {
        "application": "HybridNAS",
        "status": "running",
        "version": "1.0.0"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/health/database")
def database_health():
    try:
        supabase.table("users").select("id").limit(1).execute()

        return {
            "database": "Supabase",
            "status": "connected"
        }

    except Exception as e:
        print("Database error:", str(e))

        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )

@app.get("/health/storage")
def storage_health():
    try:
        service = get_drive_service()

        service.files().list(
            pageSize=1,
            fields="files(id, name)"
        ).execute()

        return {
            "storage": "Google Drive",
            "status": "connected"
        }

    except Exception as e:
        print("Google Drive error:", type(e).__name__)

        raise HTTPException(
            status_code=503,
            detail="Google Drive connection failed"
        )