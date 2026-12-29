import os
from fastapi import FastAPI, Depends, HTTPException, Header
from fastapi.responses import StreamingResponse
import ollama
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_KEY_CREDITS = {API_KEY: 5} if API_KEY else {}

app = FastAPI()

def verify_api_key(x_api_key: str = Header(...)):
    credits = API_KEY_CREDITS.get(x_api_key, 0)
    if credits <= 0:
        raise HTTPException(status_code=403, detail="Invalid or missing API key")
    return x_api_key

@app.post("/generate")
def generate(prompt: str, x_api_key: str = Depends(verify_api_key)):
    API_KEY_CREDITS[x_api_key] -= 1
    response = ollama.chat(model="mistral", messages=[{"role": "user", "content": prompt}])
    return {"response": response["message"]["content"]}

@app.post("/stream")
def stream_generate(prompt: str, x_api_key: str = Depends(verify_api_key)):
    API_KEY_CREDITS[x_api_key] -= 1

    def token_generator():
        stream = ollama.chat(
            model="mistral",
            messages=[{"role": "user", "content": prompt}],
            stream=True,
        )
        for chunk in stream:
            yield chunk["message"]["content"]

    return StreamingResponse(token_generator(), media_type="text/plain")