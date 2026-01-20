from sqlalchemy import Column, Integer, String, Text
from database import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_name = Column(String)
    interaction_type = Column(String)
    date = Column(String)
    time = Column(String)
    attendees = Column(String)
    topics_discussed = Column(Text)
    materials_shared = Column(Text)  # Stored as JSON string
    samples_distributed = Column(Text)  # Stored as JSON string
    sentiment = Column(String)
    outcomes = Column(Text)
    follow_up_actions = Column(Text)  # Stored as JSON string
