#!/bin/bash

# Load NVM and use Node.js 22
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"
nvm use 22

# Start backend
cd tbd_backend
source venv/bin/activate
python manage.py runserver &
BACKEND_PID=$!

# Start frontend
cd ../tbd_frontend
npm run dev &
FRONTEND_PID=$!

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
