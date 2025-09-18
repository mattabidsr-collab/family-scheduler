from fastapi import FastAPI

app = FastAPI(title="Family Scheduler API (Hello)")

@app.get("/health")
def health():
    return {"status": "ok", "service": "family-scheduler-api"}

