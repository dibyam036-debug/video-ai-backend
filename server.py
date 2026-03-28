from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS FIX (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request model
class ScriptRequest(BaseModel):
    script: str

# Test route
@app.get("/")
def home():
    return {"message": "Backend is running"}

# Main API
@app.post("/generate")
def generate_video(data: ScriptRequest):
    script = data.script

    return {
        "status": "success",
        "message": "Script received",
        "script": script
    }
