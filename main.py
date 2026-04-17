from fastapi import FastAPI
from pydantic import BaseModel
from langchain_community.llms import Ollama
import json

app = FastAPI()

llm = Ollama(model="phi")   # ✅ use phi (better than tinyllama)

class RequestData(BaseModel):
    subject: str
    days: int

@app.post("/generate")
def generate(data: RequestData):
    subject = data.subject
    days = data.days

    prompt = f"""
You are an expert teacher.

Create a HIGH-QUALITY study plan for {subject} for {days} days.

Return STRICT JSON ONLY:

{{
  "timetable": [
    {{
      "date": "Day 1",
      "time": "9:00 AM - 11:00 AM",
      "topic": "Specific topic name"
    }},
    {{
      "date": "Day 1",
      "time": "2:00 PM - 4:00 PM",
      "topic": "Next topic"
    }}
  ],

  "notes": [
    "Detailed explanation of concept 1 (3-4 lines)",
    "Detailed explanation of concept 2 (3-4 lines)",
    "Important definitions and key points"
  ],

  "questions": [
    "Explain the concept in detail with example.",
    "Differentiate between two important concepts.",
    "Write short notes on important topic.",
    "Case-based or practical question"
  ]
}}

Rules:
- Timetable must include MULTIPLE time slots per day
- Topics must be real syllabus topics of {subject}
- Notes must be detailed (not headings)
- Questions must be exam-level (not basic)
- No repetition
- Output must be clean JSON only
"""

    try:
        response = llm.invoke(prompt)

        content = response.strip()

        # Extract JSON safely
        start = content.find("{")
        end = content.rfind("}") + 1

        if start == -1 or end == -1:
            raise ValueError("No JSON found")

        json_str = content[start:end]

        parsed = json.loads(json_str)

        return parsed

    except Exception as e:
        # ✅ FALLBACK (VERY IMPORTANT)
        return {
            "timetable": [
                {"day": "Day 1", "time": "2 hours", "topic": f"Basics of {subject}"},
                {"day": "Day 2", "time": "3 hours", "topic": f"Advanced {subject}"}
            ],
            "notes": [
                f"{subject} is an important subject.",
                f"Focus on key concepts and definitions.",
                f"Practice previous year questions."
            ],
            "questions": [
                f"What is {subject}?",
                f"Explain key concepts of {subject}.",
                f"Discuss applications of {subject}."
            ],
            "error": str(e)
        }