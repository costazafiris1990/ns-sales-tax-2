from fastapi import FastAPI
app = FastAPI()

@app.get("/api/health")
def health():
    return {"ok": True}

@app.get("/api/listings")
def listings():
    return {"type": "FeatureCollection", "features": []}