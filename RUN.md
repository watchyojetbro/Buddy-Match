# How to run BuddyMatch

**Prerequisites:** MongoDB connection string ([Atlas](https://www.mongodb.com/cloud/atlas) or local `mongodb://localhost:27017`). Optional: [Mistral](https://console.mistral.ai/) API key for AI explanations.

## Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate   # Windows: source .venv/bin/activate on macOS/Linux
pip install -r requirements.txt
cp .env.example .env
```

Set `MONGO_URI` and optionally `MISTRAL_API_KEY` in `backend/.env`, then:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173 (backend must be running). Create a session, share the links, use the admin link to view matches.

**Troubleshooting:** Atlas "bad auth" → fix password in `.env`. DNS/TLS errors on Windows → `pip install "pymongo[srv]"` and `certifi`; add your IP in Atlas Network Access.
