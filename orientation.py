"""
orientation.py - Orientation IA
"""

import os
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

with open("data/hel_content.json", "r", encoding="utf-8") as f:
    hel_data = json.load(f)

formations_text = "\n".join([
    f"- {item['url']}: {item['content'][:200]}"
    for item in hel_data[:40]
])


def get_orientation(interests):
    prompt = (
        f"Tu es un conseiller d'orientation pour la HEL (Haute École de la Ville de Liège).\n"
        f"Voici les formations disponibles:\n{formations_text}\n\n"
        f"Un étudiant décrit ses intérêts: {interests}\n\n"
        f"Recommande la formation la plus adaptée en 2-3 phrases encourageantes en français."
    )
    response = client.models.generate_content(model="gemini-3.8-flash", contents=prompt)
    return response.text