"""
orchestrator.py - Niveau 3 Orchestrateur.
"""

import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def classify_question(question):
    prompt = (
        "Tu es un classificateur. Réponds UNIQUEMENT par 'HEL' ou 'GENERAL'.\n"
        "HEL = question sur la Haute École de la Ville de Liège.\n"
        "GENERAL = toute autre question.\n"
        f"Question: {question}"
    )
    response = client.models.generate_content(model="gemini-3.8-flash", contents=prompt)
    result = response.text.strip().upper()
    if "HEL" in result:
        return "HEL"
    return "GENERAL"


def orchestrate(question):
    category = classify_question(question)
    if category == "HEL":
        return {
            "answer": "Pour cette question sur la HEL, je vous recommande l'Assistant principal qui dispose des données officielles.",
            "redirect": "/chat",
            "niveau": "Niveau 1 — Assistant principal"
        }
    else:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents="Tu es un assistant intelligent. Réponds en français. Question: " + question
        )
        return {
            "answer": response.text,
            "redirect": None,
            "niveau": "Niveau 2 — Assistant IA"
        }