from langgraph.graph import StateGraph, END
from typing import TypedDict, Optional, Dict, Any
from tools import log_interaction, update_interaction_details, save_interaction
from database import SessionLocal
from models import Interaction
import json

class AgentState(TypedDict):
    message: str
    interaction_state: Optional[Dict[str, Any]]
    result: Optional[Dict[str, Any]]

def decide(state: AgentState):
    # The conditional edge handles the logic based on state
    return {}

def run_log(state: AgentState):
    output = log_interaction.invoke(state["message"])
    data = output["data"]
    
    # Ensure lists are serialized for DB if needed, but for now we keep as dict in state
    # We will serialize when saving to DB
    
    return {
        "interaction_state": data,
        "result": {"status": "logged", "message": "Interaction initialized."}
    }

def run_update(state: AgentState):
    current = state["interaction_state"]
    updates_output = update_interaction_details.invoke({
        "message": state["message"],
        "current_state": current
    })
    updates = updates_output["updates"]
    
    # Check for save intent
    should_save = updates.pop("save_interaction", False)
    
    # Merge updates
    merged = {**current, **updates}
    
    # Default result
    result_msg = {"status": "updated", "message": "Interaction updated."}
    
    # Handle Save
    if should_save:
        save_output = save_interaction.invoke({"interaction_data": merged})
        if save_output.get("status") == "success":
            result_msg = {
                "status": "saved", 
                "message": f"Interaction saved successfully (ID: {save_output.get('id')})."
            }
        else:
            result_msg = {
                "status": "error", 
                "message": f"Error saving interaction: {save_output.get('message')}"
            }
    
    return {
        "interaction_state": merged,
        "result": result_msg
    }

graph = StateGraph(AgentState)
graph.add_node("decide", decide)
graph.add_node("log", run_log)
graph.add_node("update", run_update)

graph.add_conditional_edges(
    "decide",
    lambda s: "update" if (s.get("interaction_state") and s["interaction_state"].get("hcp_name")) else "log",
    {"log": "log", "update": "update"}
)

graph.add_edge("log", END)
graph.add_edge("update", END)

graph.set_entry_point("decide")
agent = graph.compile()
