# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from agent import agent
from schemas import ChatRequest

from database import engine, Base
import models

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
def chat(payload: ChatRequest):
    result = agent.invoke({
        "message": payload.message,
        "interaction_state": payload.interaction_state,
        "result": None
    })

    return {
        "interaction_state": result.get("interaction_state"),
        "assistant": result.get("result")
    }
