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