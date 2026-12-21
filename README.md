# Dashboard Application

This repository contains a full-stack dashboard application featuring a high-performance Python/FastAPI backend and a modern React/Vite frontend.

## Prerequisites

Before you begin, ensure you have the following installed:
- **Node.js**: v18.x or higher
- **Python**: v3.9 or higher
- **npm** or **yarn**
- **Git**

---

## Project Structure

.
├── backend/            # FastAPI source code
│   ├── app/            # Application logic
│   ├── requirements.txt# Python dependencies
│   └── .env.example    # Backend environment template
├── frontend/           # React + Vite source code
│   ├── src/            # Components and hooks
│   ├── package.json    # Node dependencies
│   └── .env.example    # Frontend environment template
└── README.md

---

## Backend Setup

1. **Navigate to the backend directory:**
      cd backend
   
2. **Create and activate a virtual environment:**
      # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate

   # Windows
   python -m venv venv
   .\venv\Scripts\activate
   
3. **Install dependencies:**
      pip install --upgrade pip
   pip install -r requirements.txt
   
4. **Environment Configuration:**
      cp .env.example .env
      Open `.env` and update the database credentials and secret keys as needed.

5. **Run the server:**
      uvicorn app.main:app --reload --port 8000
      The backend API will be available at `http://localhost:8000`. You can access the interactive API documentation at `http://localhost:8000/docs`.

---

## Frontend Setup

1. **Navigate to the frontend directory:**
      cd frontend
   
2. **Install dependencies:**
      npm install
   
3. **Environment Configuration:**
      cp .env.example .env.local
      Ensure `VITE_API_BASE_URL` points to your backend instance (e.g., `http://localhost:8000/api/v1`).

4. **Launch the development server:**
      npm run dev
      The dashboard will be available at `http://localhost:5173`.

---

## Available Commands

### Backend
- `uvicorn app.main:app --reload`: Start the development server.
- `pytest`: Run the Python test suite.
- `black .`: Format the code according to PEP 8.

### Frontend
- `npm run dev`: Start the Vite development server.
- `npm run build`: Build the application for production.
- `npm run lint`: Run ESLint to check for code quality issues.
- `npm run preview`: Locally preview the production build.

---

## Production Deployment

### Backend
Use a production-grade ASGI server like Gunicorn:
gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app

### Frontend
The frontend is optimized for static hosting. After running `npm run build`, deploy the contents of the `dist/` directory to Nginx, Vercel, Netlify, or AWS S3.

---

## Troubleshooting

- **CORS Errors**: Ensure the `BACKEND_CORS_ORIGINS` in the backend `.env` file includes the URL where the frontend is running.
- **Port Conflicts**: If port 8000 or 5173 is in use, you can specify a different port using the `--port` flag for both Uvicorn and Vite.
- **Node Version**: If you encounter issues during `npm install`, ensure you are using a Long Term Support (LTS) version of Node.js.