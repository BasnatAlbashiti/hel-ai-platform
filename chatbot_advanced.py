"""
chatbot_advanced.py - Assistant IA (Niveau 2).
Uses Google Gemini API to answer questions.
"""

import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def ask_claude(question):
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Tu es un assistant intelligent de la HEL (Haute École de la Ville de Liège). Réponds en français de manière claire et utile. Question: " + question
    )
    return response.text