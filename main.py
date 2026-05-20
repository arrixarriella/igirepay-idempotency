from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import time

app = FastAPI()

store = {}

class PaymentRequest(BaseModel):
    amount: int
    currency: str


@app.post("/process-payment")
def process_payment(payload: PaymentRequest, Idempotency_Key: str = Header(None)):

    if not Idempotency_Key:
        raise HTTPException(status_code=400, detail="Idempotency-Key is required")

    if Idempotency_Key in store:
        return {
            **store[Idempotency_Key],
            "X-Cache-Hit": True
        }

    time.sleep(2)

    response = {
        "status": f"Charged {payload.amount} {payload.currency}"
    }

    store[Idempotency_Key] = response

    return response