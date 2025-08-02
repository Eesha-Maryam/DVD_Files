# Quran Recitation Comparison App - Backend

<!-- Summary of backend's purpose -->
This is the backend of the Quran Audio Recognition and Comparison System. It handles audio processing, transcription, matching with original verses, and scoring using machine learning and speech recognition techniques.

---

## 🧰 Tech Stack

<!-- Technologies used in the backend -->
- **Python** – Core backend language
- **Flask** – Web server framework
- **SpeechRecognition / Wav2Vec2** – For audio transcription (offline/online)
- **Jina Embeddings / NLP libraries** – For semantic similarity
- **MongoDB** – To store and retrieve original Quran verses and user data
- **PyDub, Librosa** – For audio processing

---

## 📁 Folder Structure

backend/
├── app.py # Main Flask app file with API endpoints
├── utils/
│ ├── audio_processing.py # Handles audio conversions, trimming
│ ├── transcriber.py # Handles transcription logic
│ └── matcher.py # Compares original text and user transcription
├── models/ # Pretrained models (if any stored locally)
├── uploads/ # Stores user uploaded audio files
├── database/ # MongoDB connection and queries
├── requirements.txt # Python dependencies
├── README.md # You're reading it :)



---

## 📌 Features

- 🎙 Upload Quranic audio recitations (`.wav`)
- 🧠 Transcribe the audio to text using offline or online ML models
- 📖 Match transcription with original verse from Quran
- 📊 Calculate match percentage or score
- 📂 Save and retrieve uploaded data

---

## 🚀 Getting Started

### 1. Clone the project and navigate into the backend folder:

git clone https://github.com/your-repo/quran-comparison-app.git
cd backend

## Create a virtual environment:

python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

## Install required dependencies:
pip install -r requirements.txt

##  Run the Flask app:
python app.py


## Environment Variables
Create a .env file if needed to store API keys or MongoDB credentials. For example:
MONGO_URI=mongodb://localhost:27017/quran-db
You can load .env using python-dotenv or directly inside app.py.