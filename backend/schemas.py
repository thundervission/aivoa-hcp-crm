from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class InteractionBase(BaseModel):
    hcp_name: Optional[str] = ""
    interaction_type: Optional[str] = ""
    date: Optional[str] = ""
    time: Optional[str] = ""
    attendees: Optional[str] = ""
    topics_discussed: Optional[str] = ""
    materials_shared: Optional[List[str]] = []
    samples_distributed: Optional[List[str]] = []
    sentiment: Optional[str] = ""
    outcomes: Optional[str] = ""
    follow_up_actions: Optional[List[str]] = []

class InteractionCreate(InteractionBase):
    pass

class Interaction(InteractionBase):
    id: int

    class Config:
        orm_mode = True

class ChatRequest(BaseModel):
    message: str
    interaction_state: Optional[Dict[str, Any]] = None
