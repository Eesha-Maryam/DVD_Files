# Quran Recitation Comparison App - Frontend

<!-- Brief description of the frontend's role in the project -->
This is the React-based frontend of the Quran Audio Recognition and Comparison System. It provides an interface for users to upload Quran recitations, view AI-generated transcriptions, compare them with original verses, and receive feedback on accuracy.

---

##  Tech Stack

<!-- Technologies and libraries used -->
- **React.js** – Frontend framework
- **Axios** – For HTTP requests to the backend
- **Tailwind CSS** – For styling components
- **HTML5 Audio Player** – To play uploaded recitations

---

##  Folder Structure

<!-- Gives an overview of how your React project is organized -->

client/
├── public/ # Static files like index.html and favicon
├── src/
│ ├── components/ # Reusable React components (e.g., UploadForm, ResultCard)
│ ├── pages/ # Page components (e.g., HomePage, ResultPage)
│ ├── App.js # Main app component with routes and layout
│ └── index.js # React entry point
├── .env # Environment variables
├── package.json # NPM dependencies and scripts
└── README.md # You're reading it :)


---

##  How to Run the Frontend

<!-- Step-by-step guide to run this part of the project locally -->

1. Open your terminal and navigate to the frontend folder:

  cd client
Install all necessary dependencies:

npm install
Start the development server:

npm start
Open your browser and go to: http://localhost:3000

## Environment Variables
<!-- Specify any environment variables needed for this frontend -->
You’ll need to connect this frontend to the backend API using an environment variable.
Create a .env file inside the client/ folder and add:

REACT_APP_BACKEND_URL=http://localhost:8000
Replace http://localhost:8000 with your actual backend URL if deployed or running on another port.