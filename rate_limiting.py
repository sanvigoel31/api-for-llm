from fastapi import FastAPI, Request
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import ollama

# Creates the limiter. It identifies each client by IP address.
limiter = Limiter(key_func=get_remote_address)

app = FastAPI()

# Stores the limiter in the app so the decorator can use it.
app.state.limiter = limiter

# When the limit is exceeded, send a 429 "Too Many Requests" response.
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/generate")
@limiter.limit("5/minute")
def generate(request: Request, prompt: str):
    response = ollama.chat(model="mistral", messages=[{"role": "user", "content": prompt}])
    return {"response": response["message"]["content"]}