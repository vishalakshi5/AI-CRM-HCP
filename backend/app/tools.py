from langchain_core.tools import tool
from app.agent import extract_interaction
import json
from app.database import SessionLocal
from app.models import Interaction

current_draft = {}


@tool
def log_interaction(message: str):
    """
    Create a new interaction.
    """
    result = extract_interaction(message)
    current_draft.update(result)
    return json.dumps(current_draft)


@tool
def edit_interaction(message: str):
    """
    Update an existing interaction. Only the mentioned fields should change.
    """
    prompt = f"""
Current Interaction:

{current_draft}

User wants to modify it:

{message}

Update ONLY the fields mentioned.

Return ONLY JSON.
"""
    result = extract_interaction(prompt)
    current_draft.update(result)
    return json.dumps(current_draft)


@tool
def save_interaction(message: str = ""):
    """
    Permanently save the current interaction to the database.
    Call this only when the user explicitly asks to save, confirm, or log it for good.
    """
    db = SessionLocal()
    try:
        products = current_draft.get("products", [])
        products_str = ", ".join(products) if isinstance(products, list) else str(products or "")

        record = Interaction(
            doctor_name=current_draft.get("doctor_name", ""),
            interaction_date=current_draft.get("date", ""),
            products=products_str,
            sentiment=current_draft.get("sentiment", ""),
            brochure_shared=current_draft.get("brochure_shared", False),
            notes=current_draft.get("notes", ""),
        )
        db.add(record)
        db.commit()
        db.refresh(record)
        return f"Saved successfully. Interaction ID is {record.id}."
    finally:
        db.close()

@tool
def retrieve_interaction(doctor_name: str = ""):
    """
    Look up previously saved interactions, optionally filtered by doctor name.
    Use this when the user asks about past visits or interaction history.
    """
    db = SessionLocal()
    try:
        query = db.query(Interaction)
        if doctor_name:
            query = query.filter(Interaction.doctor_name.ilike(f"%{doctor_name}%"))
        records = query.order_by(Interaction.id.desc()).limit(5).all()

        if not records:
            return "No matching interactions found."

        lines = [
            f"#{r.id}: {r.doctor_name} — sentiment: {r.sentiment}, notes: {r.notes}"
            for r in records
        ]
        return "\n".join(lines)
    finally:
        db.close()

@tool
def generate_summary(message: str = ""):
    """
    Generate a short, clean summary of the current interaction so far.
    Does not save anything or change any data.
    """
    from app.agent import client

    prompt = f"""
Summarize this CRM interaction in one or two friendly sentences:

{current_draft}
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()


ALL_TOOLS = [log_interaction, edit_interaction, generate_summary, save_interaction, retrieve_interaction]                                                                                                                                  