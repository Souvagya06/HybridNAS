from backend.database import supabase
from fastapi import HTTPException
from fastapi import FastAPI

app = FastAPI(
    title="HybridNAS",
    description="Hybrid Cloud NAS with Automatic Storage Offloading",
    version="1.0.0"
)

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