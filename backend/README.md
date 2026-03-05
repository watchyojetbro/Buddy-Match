# BuddyMatch Backend

FastAPI + MongoDB backend for the BuddyMatch matching platform.

## What you need to set up

### 1. MongoDB

**Option A — Local MongoDB**

- Install [MongoDB Community](https://www.mongodb.com/try/download/community) or run it with Docker:  
  `docker run -d -p 27017:27017 mongo:latest`
- In `.env` set:  
  `MONGO_URI=mongodb://localhost:27017`

**Option B — MongoDB Atlas (cloud, free tier)**

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas) and create an account.
2. Create a **free cluster** (e.g. M0).
3. **Database Access** → Add Database User → create a user and password (save them).
4. **Network Access** → Add IP Address → for development you can allow `0.0.0.0/0` (allow from anywhere).
5. **Database** → Connect → **Drivers** → **Python** → copy the connection string.
6. Replace `<password>` in the string with your database user password.
7. In `.env` set:  
   `MONGO_URI=mongodb+srv://USERNAME:PASSWORD@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority`  
   (use your actual username, password, and host.)

You don’t need to create the database or collections manually — the app creates the `buddymatch` database and the `sessions`, `mentees`, and `buddies` collections when you first use them.

### 2. Mistral API key (Phase 2 — embeddings and match explanations)

- Go to [Mistral Console](https://console.mistral.ai/), sign up, and create an API key.
- In `backend/.env` set:  
  `MISTRAL_API_KEY=your_key_here`
- With this set:
  - Every new mentee and buddy submission gets an **embedding** (vector) stored in MongoDB; matching can use **vector similarity** instead of (or in addition to) weighted scoring.
  - The admin matches endpoint accepts `?include_explanation=true` to get a short **NLP explanation** for each match (e.g. "Both share German and interest in coding.").
- If `MISTRAL_API_KEY` is empty, the app still works: no embeddings are stored and matching uses only weighted scoring; explanations are skipped.

## Run the backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate   # Windows
# source .venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
cp .env.example .env
# Edit .env and set MONGO_URI (and optionally MISTRAL_API_KEY)
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- API: http://localhost:8000  
- Interactive docs: http://localhost:8000/docs  

## API overview

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST   | `/api/sessions` | Create session → returns admin, mentee, buddy tokens |
| GET    | `/api/sessions/{token}` | Get session info + counts |
| POST   | `/api/mentees?token=...` | Submit mentee form (use mentee token) |
| GET    | `/api/mentees?token=...` | List mentees (admin token only) |
| POST   | `/api/buddies?token=...` | Submit buddy form (use buddy token) |
| GET    | `/api/buddies?token=...` | List buddies (admin token only) |
| GET    | `/api/admin/mentees/{id}/matches?token=...` | Top buddy matches for a mentee (admin token) |
