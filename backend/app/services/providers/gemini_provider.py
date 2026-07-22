import google.generativeai as genai
from app.config import settings

genai.configure(api_key=settings.GEMINI_API_KEY)


def call_gemini(prompt: str, model: str = "gemini-1.5-pro") -> str:
    gen_model = genai.GenerativeModel(model)
    response = gen_model.generate_content(prompt)
    return response.text
