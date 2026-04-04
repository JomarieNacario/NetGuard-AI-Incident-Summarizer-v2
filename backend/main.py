from fastapi import FastAPI
from redis import Redis
import os

app = FastAPI()

redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
# redis = Redis.from_url(redis_url)

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/")
def root():
    return {"message": "NetGuard Analyst API"}
