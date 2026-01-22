# AI-First CRM – HCP Log Interaction Module (AIVOA Assignment)

> **Submission Note:** Please find my assignment attached.

## Overview
This project implements an **AI-First Customer Relationship Management (CRM)** module focused on logging interactions with **Healthcare Professionals (HCPs)**.

The system is designed from the perspective of a **life sciences field representative** and supports logging interactions through both **structured forms** and **conversational chat interfaces**.

All interaction data is processed through an **AI agent built using LangGraph**, ensuring controlled, consistent, and intelligent behavior.

---

## Core Features
- Log HCP interactions via structured form or chat
- Automatically generate AI summaries for each interaction
- Edit existing interactions with regenerated AI summaries
- Retrieve all interactions for a specific HCP
- Generate AI summaries across complete HCP interaction history
- Single AI agent controlling all system logic (AI-first design)

---

## Tech Stack

### Frontend
- React
- Redux Toolkit
- Axios
- Google Inter Font

### Backend
- Python
- FastAPI
- LangGraph (AI Agent Framework)
- Groq LLM (`llama-3.3-70b-versatile`)
- SQLite (used for development; PostgreSQL compatible)

---

## AI & Agent Architecture
The system follows an **AI-first architecture**:
- The frontend never calls the LLM directly
- All intelligence is controlled by a LangGraph agent
- Each system action is executed via a dedicated agent tool

---


## LangGraph Tools Implemented

1. `log_interaction`  
   Logs a new interaction by extracting details from natural language.

2. `update_interaction_details`  
   Updates specific fields in the interaction form based on user chat commands. intelligently handles list updates (appending/removing items) and maintains context.

3. `save_interaction`  
   Persists the current interaction data to the database (SQLite) upon user confirmation.

4. `infer_sentiment` (Internal)
   Analyzes the sentiment of the interaction text.

5. `suggest_followup` (Internal)
   Suggests professional follow-up actions based on topics and sentiment.

---

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 14+
- Groq API Key

### Backend Setup
1. Navigate to `backend/`:
   ```bash
   cd backend
   ```
2. Create and activate virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create `.env` file with your Groq API key:
   ```
   GROQ_API_KEY=your_key_here
   ```
5. Run the server:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend Setup
1. Navigate to `frontend/`:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm start
   ```

## Usage
- Open the frontend (usually `http://localhost:3000`).
- Use the chat interface to log an interaction (e.g., "I met Dr. Smith today...").
- The form on the left will auto-fill.
- You can modify details via chat ("Add 'Brochure' to materials", "Change date to tomorrow").
- When satisfied, ask the agent to "Save this interaction".


## LLM Selection Note

The original specification referenced the Groq model:

gemma2-9b-it

This model has been **officially decommissioned by Groq**.

As explicitly allowed in the assignment brief, the system uses:

llama-3.3-70b-versatile

The architecture is **model-agnostic**, and no agent or tool logic required changes.

# aivoa-hcp-crm
