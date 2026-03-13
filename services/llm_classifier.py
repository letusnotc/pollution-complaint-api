import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

def classify_text(text):
    prompt = f"""
    Classify complaint into:
    water pollution / air pollution / noise pollution / None of these

    Return only one label.

    Complaint: {text}
    """

    response = model.generate_content(prompt)
    return response.text.strip().lower()