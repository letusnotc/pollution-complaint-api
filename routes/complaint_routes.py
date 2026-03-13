from flask import Blueprint, request, jsonify
import os
import json

from services.llm_classifier import classify_text
from services.final_decision import process_complaint

complaint_bp = Blueprint("complaint", __name__)

UPLOAD_FOLDER = "uploads"

@complaint_bp.route("/classify", methods=["POST"])
def classify():
    """
    Complaint Classification API
    ---
    tags:
      - Complaint
    consumes:
      - multipart/form-data
    parameters:
      - name: text
        in: formData
        type: string
        required: true
      - name: file
        in: formData
        type: file
        required: true
    responses:
      200:
        description: Complaint processed successfully
    """

    text = request.form.get("text")
    file = request.files.get("file")

    if not text or not file:
        return jsonify({
            "error": "text and file are required"
        }), 400

    # -------- LLM Classification --------
    category = classify_text(text)

    # -------- Save File --------
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    # -------- Final Verification --------
    result = process_complaint(category, file_path)

    # -------- Clean Gemini JSON --------
    if isinstance(result, str):
        try:
            result = result.replace("```json", "").replace("```", "").strip()
            result = json.loads(result)
        except Exception:
            result = {
                "raw_output": result
            }

    return jsonify({
        "category": category,
        "result": result
    })