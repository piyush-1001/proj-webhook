from fastapi import FastAPI

from apps.provider_service.schemas import EventPayload
from apps.provider_service.service import send_webhook

app = FastAPI()

@app.get("/")
def health():
    return {"status": "producer running"}


@app.post("/send-test-webhook")
async def trigger_webhook():

    payload = EventPayload(
        event="user.created",
        data={
            "username": "piyush",
            "email": "piyush@example.com"
        }
    )

    result = await send_webhook(
        payload.model_dump()
    )

    return {
        "message": "Webhook sent",
        "delivery_result": result
    }