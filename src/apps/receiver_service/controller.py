from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .db import SessionLocal
from .models import WebhookEvent
from .schemas import WebhookPayload

router = APIRouter()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/webhook")
async def receive_webhook(
    payload: WebhookPayload,
    db: Session = Depends(get_db)
):
    webhook_event = WebhookEvent(
        event_type=payload.event,
        payload=payload.model_dump()
    )

    db.add(webhook_event)
    db.commit()
    db.refresh(webhook_event)

    return {
        "message": "Webhook stored successfully",
        "id": webhook_event.id
    }