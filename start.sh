#!/bin/bash
# ─────────────────────────────────────────────────────────────────
# RasoiAI — Start both Django backend and React frontend
# Usage: ./start.sh
# ─────────────────────────────────────────────────────────────────

set -e

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
RESET='\033[0m'

echo ""
echo -e "${CYAN}🍛  RasoiAI — Indian Cuisine Classifier${RESET}"
echo -e "${CYAN}────────────────────────────────────────${RESET}"
echo ""

# ── Backend ──────────────────────────────────────────────────────
echo -e "${YELLOW}[1/2] Starting Django backend on :8000 ...${RESET}"

cd backend

# Create venv if not exists
if [ ! -d "venv" ]; then
  echo "  Creating virtual environment..."
  python3 -m venv venv
fi

source venv/bin/activate

# Install dependencies quietly
pip install -r requirements.txt -q

# Check model file
if [ ! -f "models/indian_food_classifier.h5" ]; then
  echo ""
  echo -e "  ⚠️  ${YELLOW}Model file not found at backend/models/indian_food_classifier.h5${RESET}"
  echo "     The frontend will run in Demo Mode (simulated predictions)."
  echo "     Copy your trained .h5 file to backend/models/ to enable real inference."
  echo ""
fi

python manage.py runserver 8000 &
BACKEND_PID=$!
echo -e "  ${GREEN}✓ Backend running (PID: $BACKEND_PID)${RESET}"

cd ..

# ── Frontend ─────────────────────────────────────────────────────
echo ""
echo -e "${YELLOW}[2/2] Starting React frontend on :3000 ...${RESET}"

cd frontend

# Install node modules if needed
if [ ! -d "node_modules" ]; then
  echo "  Installing npm packages..."
  npm install --silent
fi

npm run dev &
FRONTEND_PID=$!
echo -e "  ${GREEN}✓ Frontend running (PID: $FRONTEND_PID)${RESET}"

cd ..

# ── Done ─────────────────────────────────────────────────────────
echo ""
echo -e "${GREEN}🚀  RasoiAI is live!${RESET}"
echo ""
echo -e "  Frontend  →  ${CYAN}http://localhost:3000${RESET}"
echo -e "  API       →  ${CYAN}http://localhost:8000/api/classify/${RESET}"
echo -e "  Health    →  ${CYAN}http://localhost:8000/api/health/${RESET}"
echo ""
echo -e "  Press ${YELLOW}Ctrl+C${RESET} to stop all servers"
echo ""

# Keep script running; kill children on exit
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; echo ''; echo 'Servers stopped.'" EXIT
wait
