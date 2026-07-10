from groq import Groq
from app.config import GROQ_API_KEY
import json
from datetime import date

client = Groq(api_key=GROQ_API_KEY)


def extract_interaction(text):
    today_str = date.today().strftime("%Y-%m-%d")

    prompt = f"""
You are an AI CRM assistant.

Extract the following fields from the doctor's interaction.

Today's actual date is {today_str}.

For "date":
- Today's actual date is {today_str}. Use this to calculate any relative date mentioned.
- Handle phrases like "today", "yesterday", "last Monday", "two days ago", "last week", etc. by calculating the real calendar date relative to {today_str}.
- If the user mentions a specific date, convert it to YYYY-MM-DD format.
- If no date is mentioned at all, use {today_str}.
Always return the date as YYYY-MM-DD.

Return ONLY valid JSON.

Do NOT use markdown.
Do NOT wrap the JSON in ```json.
Do NOT add explanations.

Return exactly in this format:

{{
    "doctor_name": "",
    "products": [],
    "sentiment": "",
    "brochure_shared": false,
    "notes": "",
    "date": ""
}}

Conversation:
{text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    result = response.choices[0].message.content

    result = result.replace("```json", "")
    result = result.replace("```", "")
    result = result.strip()

    print("Groq Response:")
    print(repr(result))

    try:
        return json.loads(result)
    except json.JSONDecodeError:
        print("Invalid JSON received from Groq:")
        print(result)

        return {
            "error": "Invalid JSON from LLM",
            "raw_response": result
        }