# HRMS Lite

A lightweight Human Resource Management System built using FastAPI, MongoDB, and React.

## Tech Stack

- Backend: FastAPI
- Database: MongoDB Atlas
- Frontend: React (Vite)
- Deployment: Render + Vercel

## Features

- Add employee
- View employees
- Delete employee
- Mark attendance
- View attendance per employee
- Server-side validation
- Proper HTTP status codes
- Production-ready structure

## Run Backend

cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload

## Run Frontend

cd frontend
npm install
npm run dev

## Environment Variables

Backend:
MONGODB_URL=your_connection_string
FRONTEND_URL=http://localhost:5173

Frontend:
VITE_API_BASE_URL=http://localhost:8000