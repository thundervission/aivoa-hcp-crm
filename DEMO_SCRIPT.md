# Task 1 Demo Script

## 1. Introduction (1 min)
- **Start with functionality**: "Hi, this is [Your Name]. This is my submission for Task 1: The AI-First CRM - HCP Log Interaction Module."
- **Understanding**: Briefly explain your understanding: "I built a system where an AI agent acts as an intermediary between the user and the database. Instead of filling forms manually, the user converses with the AI, which intelligently extracts, updates, and validates data."

## 2. Frontend Walkthrough (2 min)
- **Show the UI**: Point out the split screen.
    - **Left**: Read-only Interaction Details Form (visual feedback).
    - **Right**: Chat Interface (user input).
- **Explain Design**: "The design ensures the user focuses on the conversation while the system handles the data entry."

## 3. Tool Demonstration (5-7 min)
Walk through the 5 tools in action:

**Step 1: Log Interaction**
- **Action**: Type: "I met Dr. Alice Smith today at 10 AM to discuss the new cardiology drug."
- **Observation**: The form populates. The AI confirms.
- **Tools Used**: `log_interaction`, `infer_sentiment`.

**Step 2: Update Details (Complex)**
- **Action**: Type: "Add 'Clinical Study A' and 'Patient Brochure' to the materials shared."
- **Observation**: The 'Materials Shared' list updates to include these items without losing previous data.
- **Tools Used**: `update_interaction_details`.

**Step 3: Refine Data**
- **Action**: Type: "Actually, remove 'Patient Brochure' and mark the sentiment as Positive."
- **Observation**: List updates, Sentiment field changes to 'Positive'.
- **Tools Used**: `update_interaction_details`, `infer_sentiment` (implicitly or explicitly).

**Step 4: Search HCP (Simulated)**
- **Action**: Mention this happens implicitly when identifying "Dr. Alice Smith" (or you can show a specific "Who is Dr. Smith?" query if supported, otherwise just explain the `search_hcp` tool logic).

**Step 5: Save (Persistence)**
- **Action**: Type: "Looks good, please save this interaction."
- **Observation**: System confirms "Interaction saved successfully" with an ID.
- **Tools Used**: `save_interaction`.

## 4. Code Architecture (3 min)
- **Switch to VS Code / IDE**.
- **Agent Flow**: "The core is in `backend/agent.py`. I used `LangGraph` to define a state machine."
- **Tools**: Show `backend/tools.py`. "Here are the tools. I improved `update_interaction_details` to handle list modifications by passing the current state to the LLM."
- **Persistence**: Show `save_interaction` tool. "This handles partial updates validation and writes to SQLite."

## 5. Conclusion
- "This architecture allows for scalable, conversational data entry. Thank you."
