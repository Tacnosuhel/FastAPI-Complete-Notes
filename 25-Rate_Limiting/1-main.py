from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

app = FastAPI()

# ---------------- Limiter Setup ----------------

# Limiter object create kar rahe hain.
# key_func batata hai ki kis basis par user ki requests count hongi.
# get_remote_address client ka IP address identify karta hai.
limiter = Limiter(key_func=get_remote_address)

# Limiter object ko FastAPI application ke state mein store kar rahe hain.
# Isse SlowAPI application ke saath limiter ko associate kar sakta hai.
app.state.limiter = limiter


# ---------------- Error Handler ----------------

# Jab bhi RateLimitExceeded exception aayega,
# FastAPI automatically is function ko execute karega.
@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request: Request, exc: RateLimitExceeded):

    # Client ko custom JSON response return karenge.
    return JSONResponse(
        status_code=429,  # HTTP 429 = Too Many Requests
        content={
            "detail": "Too Many Requests"
        }
    )


# ---------------- Rate Limit API ----------------

@app.get("/data")

# Ek client IP se maximum 5 requests per minute allow hongi.
# 6th request par RateLimitExceeded exception aayega.
@limiter.limit("5/minute")
def get_data(request: Request):

    # SlowAPI ko request parameter chahiye hota hai
    # taaki woh client ko identify karke requests count kar sake.
    return {
        "message": "Success"
    }