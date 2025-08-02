# Quran Audio Recognition and Comparison System

This project is an AI-based web application that allows users to upload Quran recitations, which are then processed and compared against reference recitations using speech recognition and scoring models.

The system consists of:
- A **React-based frontend**
- A **Node.js-based backend**
- A **DeepSpeech-based Quran speech recognition model**

---

## Folder Structure

├── client/ # React frontend
├── server/ # Node.js backend
├── ml-model/ # AI model files and related utilities
│ ├── quran_model.pb # Trained speech recognition model
│ ├── quran.scorer # DeepSpeech scorer file
│ ├── saved_Audio/ # Uploaded audio files
│ ├── transcript/ # Auto-generated transcripts
│ ├── quran_uthmani/ # Quran text in Uthmani script
│ ├── TextComparator/ # Text comparison logic
│ ├── quran_tracker/ # Audio tracking and visualization
│ ├── requirements.txt # Python dependencies
│ └── README.md # Model-specific notes
├── .env.example # Sample environment config
├── package.json # Frontend dependencies
├── README.md # This file


---

##  Running the Frontend (React)

 Navigate to the `client` folder:

   cd client

Install frontend dependencies:
npm install
Start the React app:
npm start

---

## Running the Backend (Node.js)

Navigate to the server folder:
cd server
Create and activate a virtual environment if you're using Python in backend:
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
Install backend dependencies:
pip install -r ../ml-model/requirements.txt
Run the backend server:
uvicorn main:app --reload

---

### Model Details

Model File: quran_model.pb

Scorer: quran.scorer

Framework: Mozilla DeepSpeech

Input: .wav audio file of Quran recitation

Output: Transcribed text using trained model

Purpose: To compare user recitation with authentic Quran verses

---

## Configuration

Set environment variables using .env files in both the frontend and backend (if needed).
Example .env:

REACT_APP_BACKEND_URL=http://localhost:8000
MONGODB_URI=mongodb://localhost:27017/quranApp
PORT=8000

---

### Available Frontend Scripts (CRA Default)

In the project directory (client/), you can run:
npm start
Runs the app in development mode at http://localhost:3000

npm test
Launches the test runner.

npm run build
Builds the app for production to the build/ folder.

npm run eject
Ejects the configuration (one-way operation).


##  Setup Guide

All setup instructions and environment details are available in the `/setup` folder.
