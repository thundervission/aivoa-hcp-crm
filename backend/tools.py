from langchain_core.tools import tool
from llm import call_llm
import json
from datetime import date
from typing import Dict, Any, List
from database import SessionLocal
from models import Interaction
import json

# -------------------------------
# TOOL 1: Log Interaction
# -------------------------------
@tool(description="Extract full interaction details and populate form")
def log_interaction(message: str) -> dict:
    system = """
You are a JSON generator.
STRICT RULES:
- Output ONLY valid JSON
- No explanations
- No markdown
- No code fences
- No text outside JSON

Schema:
{
  "hcp_name": "",
  "interaction_type": "Meeting",
  "date": "DD-MM-YYYY",
  "time": "HH:MM",
  "attendees": "",
  "topics_discussed": "",
  "materials_shared": ["Material 1", "Material 2"],
  "samples_distributed": ["Sample 1"],
  "sentiment": "Neutral",
  "outcomes": "",
  "follow_up_actions": ["Action 1"]
}
"""

    raw_output = call_llm(system, message).strip()

    try:
        data = json.loads(raw_output)
    except json.JSONDecodeError:
        data = {
            "hcp_name": "",
            "interaction_type": "Meeting",
            "date": str(date.today()),
            "time": "",
            "attendees": "",
            "topics_discussed": message,
            "materials_shared": [],
            "samples_distributed": [],
            "sentiment": "Neutral",
            "outcomes": "",
            "follow_up_actions": []
        }

    return {
        "action": "log_interaction",
        "data": data
    }


# -------------------------------
# TOOL 2: Update Interaction Details (Edit)
# -------------------------------
@tool(description="Update specific fields in the interaction form")
def update_interaction_details(message: str, current_state: dict) -> dict:
    system = f"""
You are an AI assistant updating a JSON object for an HCP interaction.

CURRENT STATE:
{json.dumps(current_state, indent=2)}

INSTRUCTIONS:
1. Return ONLY valid JSON with the fields to be updated.
2. For LIST fields (e.g., 'materials_shared', 'samples_distributed', 'follow_up_actions'):
   - Provide the COMPLETE new list.
   - If adding 'X', return [existing..., 'X'].
   - If removing 'Y', return [existing without 'Y'].
3. If the user explicitly asks to SAVE, LOG, SUBMIT, or FINISH the interaction, include a key "save_interaction": true.
4. No markdown, no code fences.
"""

    raw_output = call_llm(system, message).strip()

    try:
        updates = json.loads(raw_output)
    except json.JSONDecodeError:
        updates = {}

    return {
        "action": "update_interaction_details",
        "updates": updates
    }


# -------------------------------
# TOOL 2.5: Save Interaction
# -------------------------------
@tool(description="Persist the interaction to database")
def save_interaction(interaction_data: dict) -> dict:
    # Remove temporary keys if present
    data_to_save = interaction_data.copy()
    if "save_interaction" in data_to_save:
        del data_to_save["save_interaction"]

    # Convert lists to JSON strings for storage
    for key in ["materials_shared", "samples_distributed", "follow_up_actions"]:
        if key in data_to_save and isinstance(data_to_save[key], list):
            data_to_save[key] = json.dumps(data_to_save[key])
    
    # Ensure date/time are strings if needed (already strings in schema)

    db = SessionLocal()
    try:
        db_interaction = Interaction(**data_to_save)
        db.add(db_interaction)
        db.commit()
        db.refresh(db_interaction)
        return {"status": "success", "id": db_interaction.id, "message": "Interaction saved successfully."}
    except Exception as e:
        db.rollback()
        return {"status": "error", "message": str(e)}
    finally:
        db.close()


# -------------------------------
# TOOL 3: Infer Sentiment
# -------------------------------
@tool(description="Infer sentiment from message")
def infer_sentiment(message: str) -> dict:
    sentiment = call_llm(
        "Classify sentiment strictly as Positive, Neutral, or Negative. Return ONLY the word.",
        message
    ).strip().title()

    if sentiment not in ["Positive", "Neutral", "Negative"]:
        sentiment = "Neutral"

    return {"sentiment": sentiment}


# -------------------------------
# TOOL 4: Suggest Follow-up
# -------------------------------
@tool(description="Suggest follow-up action")
def suggest_followup(topics: str, sentiment: str) -> dict:
    action = call_llm(
        "Suggest ONE professional follow-up action for a pharma rep in one short sentence.",
        f"Topics: {topics}, Sentiment: {sentiment}"
    ).strip()

    return {"follow_up": action}

# -------------------------------
# TOOL 5: Search HCP
# -------------------------------
@tool(description="Search for an HCP by name")
def search_hcp(query: str) -> dict:
    # simulated search
    return {"hcp_name": query}
