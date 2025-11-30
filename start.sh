#!/bin/bash
# Start backend
.venv/bin/uvicorn backend.app.main:app --reload --port 7777 &
BACKEND_PID=$!

# Start frontend
cd frontend
npm run dev &
FRONTEND_PID=$!

# Trap SIGINT to kill both
trap "kill $BACKEND_PID $FRONTEND_PID" SIGINT

wait
