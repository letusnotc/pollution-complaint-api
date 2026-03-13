import google.generativeai as genai
from config import GEMINI_API_KEY
from PIL import Image, ImageFilter

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

def preprocess_image(image_path):
    image = Image.open(image_path).convert("RGB")

    image.thumbnail((768, 768))
    image = image.filter(ImageFilter.SHARPEN)

    processed_path = image_path.replace(".", "_processed.")
    image.save(processed_path)

    return processed_path

def verify_scene(image_path, category):
    processed_path = preprocess_image(image_path)

    prompt = f"""
    Verify whether this image supports a complaint of {category}.

    Return JSON only:
    {{
      "verified": true or false,
      "reason": "short reason under 20 words tells what main visible evidence caused decision"
    }}
    """

    uploaded_file = genai.upload_file(processed_path)

    response = model.generate_content([prompt, uploaded_file])

    return response.text