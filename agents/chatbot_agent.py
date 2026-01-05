# agents/chatbot_agent.py

import json
import os
import time
from google import genai
from google.genai.errors import ServerError


class ChatbotAgent:
    def __init__(self, report_path: str):
        self.report_path = report_path
        self._load_report()
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    def _load_report(self):
        with open(self.report_path, "r", encoding="utf-8") as f:
            self.report = json.load(f)

    def ask(self, question: str) -> str:
        prompt = f"""
    You are a data analysis assistant.

    Rules:
    - Answer ONLY the user's question.
    - Do NOT summarize unless explicitly asked.
    - Do NOT return JSON.
    - Use only the analysis report.
    - If info is missing, say "Information not available in the analysis report."

    ANALYSIS REPORT:
    {json.dumps(self.report, indent=2)}

    USER QUESTION:
    {question}

    ANSWER:
    """

        retries = 3
        for attempt in range(retries):
            try:
                response = self.client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )
                
                if hasattr(response, "text") and response.text:
                    return response.text.strip()

                if hasattr(response, "candidates"):
                    return (
                        response.candidates[0]
                        .content.parts[0]
                        .text.strip()
                    )

                return "No answer could be generated from the analysis report."

            except Exception as e:
                if attempt < retries - 1:
                    time.sleep(2)
                else:
                    return (
                        "The AI service is temporarily busy or unavailable. "
                        "Please try again shortly."
                    )
