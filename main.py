from fastapi import FastAPI, HTTPException, Request
import time

app = FastAPI()

LIMIT = 5
WINDOW = 60
rate_limit_store = {}

@app.get("/send")
def send(request: Request):
    ip = request.client.host
    current_time = time.time()

    if ip not in rate_limit_store:
        rate_limit_store[ip] = []

    # Remove expired timestamps
    timestamps = [
        t for t in rate_limit_store[ip]
        if current_time - t < WINDOW
    ]

    rate_limit_store[ip] = timestamps

    if len(timestamps) >= LIMIT:
        raise HTTPException(status_code=429, detail="Too many requests")

    timestamps.append(current_time)

    return {"message": "Request allowed"}