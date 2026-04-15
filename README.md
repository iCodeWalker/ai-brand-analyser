Frontend:
cd frontend
npm install
npm start

Backend : 
cd backend
npm install
node index.js

ML:
cd ml-service
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
