import httpx


async def send_webhook(payload: dict):

    receiver_url = "http://receiver-service:8000/webhook"

    async with httpx.AsyncClient() as client:

        response = await client.post(
            receiver_url,
            json=payload
        )

    return {
        "status_code": response.status_code,
        "response": response.json()
    }
