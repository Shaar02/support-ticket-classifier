
from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Literal
import sqlite3

app = FastAPI(title="Support Ticket Classifier")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"]
)

API_KEY = "demo123"

# Database setup
def init_db():
    conn = sqlite3.connect("tickets.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT,
            category TEXT,
            confidence REAL,
            rationale TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()


# Input validation
class TicketRequest(BaseModel):
    query: str = Field(min_length=5, max_length=2000)


# Output validation
class TicketResponse(BaseModel):
    category: Literal["Bug", "Billing", "Feature Request"]
    confidence: float = Field(ge=0, le=1)
    rationale: str


# Structured prompt
def build_prompt(query):
    return f"""
    You are a customer support classification assistant.

    Classify the query into:
    Bug, Billing, or Feature Request.

    Return JSON containing:
    category, confidence, rationale.

    Customer query: {query}
    """


# Demo classification logic
# This can later be replaced with a real LLM.
def classify_query(query):
    prompt = build_prompt(query)
    q = query.lower()

    if any(word in q for word in [
        "payment", "invoice", "refund", "charge", "billing"
    ]):
        result = {
            "category": "Billing",
            "confidence": 0.95,
            "rationale": "The query relates to payment or billing."
        }

    elif any(word in q for word in [
        "new feature", "add feature", "suggestion", "would like"
    ]):
        result = {
            "category": "Feature Request",
            "confidence": 0.90,
            "rationale": "The customer is requesting a new feature."
        }

    else:
        result = {
            "category": "Bug",
            "confidence": 0.85,
            "rationale": "The query appears to describe a technical problem."
        }

    return TicketResponse(**result)


@app.post("/classify", response_model=TicketResponse)
def classify_ticket(
    ticket: TicketRequest,
    x_api_key: str = Header(...)
):
    # Authentication check
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    result = classify_query(ticket.query)

    # Save result in SQLite
    conn = sqlite3.connect("tickets.db")
    conn.execute(
        """INSERT INTO tickets
        (query, category, confidence, rationale)
        VALUES (?, ?, ?, ?)""",
        (
            ticket.query,
            result.category,
            result.confidence,
            result.rationale
        )
    )
    conn.commit()
    conn.close()

    return {
        "category": result.category,
        "confidence": result.confidence,
        "rationale": result.rationale
    }
