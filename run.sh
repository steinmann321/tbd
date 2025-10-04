#!/bin/bash

# TBD Project Runner
# Usage:
#   ./run.sh           - Run in development mode (separate servers)
#   ./run.sh prod      - Run in production mode (Django serves Vue)
#   ./run.sh build     - Build Vue and run in production mode

set -e  # Exit on error

MODE="${1:-dev}"

# Load NVM and use Node.js 22
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"
nvm use 22

# Color output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

case "$MODE" in
  dev)
    echo -e "${GREEN}Starting in DEVELOPMENT mode...${NC}"
    echo -e "${BLUE}Backend: http://localhost:8000${NC}"
    echo -e "${BLUE}Frontend: http://localhost:5173${NC}"
    echo ""

    # Start backend
    cd tbd_backend
    source venv/bin/activate
    python manage.py runserver &
    BACKEND_PID=$!

    # Start frontend
    cd ../tbd_frontend
    npm run dev &
    FRONTEND_PID=$!

    # Cleanup on exit
    trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null" EXIT

    # Wait for both processes
    wait $BACKEND_PID $FRONTEND_PID
    ;;

  prod)
    echo -e "${GREEN}Starting in PRODUCTION mode...${NC}"
    echo -e "${YELLOW}Django will serve the Vue frontend${NC}"
    echo -e "${BLUE}Server: http://localhost:8000${NC}"
    echo ""

    # Enable frontend serving
    touch tbd_backend/.serve_frontend

    # Start Django only
    cd tbd_backend
    source venv/bin/activate
    python manage.py runserver
    ;;

  build)
    echo -e "${GREEN}Building Vue frontend...${NC}"
    cd tbd_frontend
    npm run build

    echo ""
    echo -e "${GREEN}Starting in PRODUCTION mode...${NC}"
    echo -e "${YELLOW}Django will serve the built Vue frontend${NC}"
    echo -e "${BLUE}Server: http://localhost:8000${NC}"
    echo ""

    # Enable frontend serving
    touch ../tbd_backend/.serve_frontend

    # Start Django only
    cd ../tbd_backend
    source venv/bin/activate
    python manage.py runserver
    ;;

  *)
    echo "Usage: $0 [dev|prod|build]"
    echo "  dev   - Development mode: separate servers (default)"
    echo "  prod  - Production mode: Django serves Vue (requires built frontend)"
    echo "  build - Build Vue and run in production mode"
    exit 1
    ;;
esac
