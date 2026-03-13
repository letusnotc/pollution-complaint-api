# AI-Powered Complaint Verification API

This is a Flask-based API application designed to automatically classify and verify environmental complaints (such as Water, Air, and Noise pollution) using **Google Gemini 2.5 Flash** and multimedia processing tools.

The system intelligentally analyzes a user's text description to determine the pollution category and cross-verifies it against the uploaded evidence (images or video/audio recordings) to ensure the claim is valid before taking further action.

---

## 🚀 Features
- **Intelligent Text Classification**: Automatically categorizes complaints into *Water Pollution*, *Air Pollution*, *Noise Pollution*, or *None* using LLM.
- **Image Verification**: Compresses, sharpens, and analyzes uploaded images to verify if the visual evidence matches the claimed pollution type.
- **Audio/Video Verification**: Uses `ffmpeg` to trim videos and extract frames or audio segments to evaluate acoustic evidence, indoor/outdoor reverberation, and visual consistency for noise and other pollution claims.
- **Automated Workflows**: A unified pipeline that receives the text and files, classifies the complaint, processes the media, and responds with a final automated decision.
- **Swagger UI Integration**: Built-in API documentation directly accessible via Swagger.

---

## 🛠️ Project Architecture

```
complaint_api/
│
├── app.py                     # Main Flask application and entry point
├── config.py                  # Configuration file holding Gemini API keys and upload folders
├── requirements.txt           # Python dependencies (to be populated)
│
├── routes/
│   └── complaint_routes.py    # Endpoint logic for /classify
│
├── services/
│   ├── llm_classifier.py      # Uses Gemini to classify natural language text
│   ├── image_verifier.py      # Preprocesses images and verifies them against the category
│   ├── audio_verifier.py      # Trims and processes audio/video clips for verification
│   ├── final_decision.py      # Controller deciding routing based on media format and category
│   └── video_processor.py     # Utilities for video handling
│
├── uploads/                   # Temporary directory for uploaded raw files
└── outputs/
    ├── frames/                # Extracted video frames 
    └── audio/                 # Trimmed audio files
```

---

## ⚙️ Prerequisites

1. **Python 3.8+**
2. **FFmpeg**: Must be installed on your system and added to your environment `PATH` (used for audio/video processing in `audio_verifier.py` and `final_decision.py`).
3. **Google Gemini API Key**: You need an active API key from Google AI Studio.

---

## 💻 Installation & Setup

1. **Clone or Download the Repository**
   Ensure you are in the project root directory (`complaint_api/`).

2. **Install Dependencies**
   Install the required Python packages:
   ```bash
   pip install flask flasgger google-generativeai Pillow
   ```
   *(Note: Add these to `requirements.txt` if not already present.)*

3. **Configure API Key**
   Open `config.py` and replace the placeholder API key with your actual Gemini API Key:
   ```python
   GEMINI_API_KEY = "Your-Actual-Gemini-Api-key"
   ```

4. **Ensure Folder Structure exists**
   Make sure the output parsing folders exist:
   ```bash
   mkdir uploads
   mkdir -p outputs/frames
   mkdir -p outputs/audio
   ```

---

## ▶️ Running the Application

Start the Flask server by running:
```bash
python app.py
```
The server will start in debug mode on `http://127.0.0.1:5000/`.

---

## 📡 API Endpoints

### `POST /classify`

Accepts a multiform-data request with the complaint text and an evidence file.

- **Parameters** (FormData):
  - `text` (String, Required): The description of the complaint.
  - `file` (File, Required): The image (jpg, jpeg, png) or video (mp4, mov, avi) evidence.

- **Response format**:
```json
{
  "category": "noise pollution",
  "result": {
    "decision": "verified",
    "acoustic_evidence": "loud drilling sounds prominent",
    "visual_consistency": "construction equipment visible",
    "reason": "consistent construction noise"
  }
}
```

### Swagger Documentation
You can test the endpoints and observe the payload directly from the Swagger UI by navigating to:
`http://127.0.0.1:5000/apidocs` (if Flasgger is configured natively)

---

## 🧠 How the Verification Works Under the Hood

1. **Category Parsing**: When `text` is hit, `services/llm_classifier.py` asks Gemini 2.5 Flash to bucket the complaint into recognized categories.
2. **Media Processing**: 
   - If the complaint is purely visual (Water/Air) and a video is provided, `final_decision.py` uses FFmpeg to find the video's midpoint and extract a single frame for visual processing.
   - If the complaint is audio-based (Noise), it trims the video to 8 seconds max to capture acoustic signatures without exceeding LLM context limits.
3. **LLM Verification**: The processed media and explicitly crafted prompts are fed to Gemini to determine if the description correctly aligns with the media payload. The system asks for deterministic boolean validations and short reasoning.
