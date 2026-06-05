from fastapi import FastAPI
from apps.receiver_service import receiver_router

from apps.receiver_service.db import engine, Base
from apps.receiver_service.models import WebhookEvent

Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(receiver_router)
@app.get("/")
def health():
    return {"status": "running"}
