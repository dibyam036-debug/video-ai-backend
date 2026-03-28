from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ScriptRequest(BaseModel):
    script: str

@app.get("/")
def home():
    return {"message": "Backend is running"}

@app.post("/generate")
def generate_video(data: ScriptRequest):
    script = data.script

    return {
        "status": "success",
        "message": "Script received",
        "script": script
    }
