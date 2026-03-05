# BuddyMatch

Full-stack web app for matching new international students (mentees) with higher-semester buddies. Admins create a session, share mentee and buddy form links, and view a dashboard with ranked match suggestions and optional AI-generated explanations (Mistral).

---

## Motivation

BuddyMatch was inspired by supporting international students as a buddy at my university. The first version uses a **weighted scoring system** (languages, interests, hobbies, support needs). I later added **Mistral** for profile embeddings and optional AI-generated match explanations, with a rule-based fallback when no API key is set.

---

## Live demo

XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX will change after deployment 

---

## What it does

* You create a **matching session** and get three links:

  * one for the **admin dashboard** (keep it private)
  * one for **mentees to sign up**
  * one for **buddies to sign up**

* Mentees and buddies fill out a short form:

  * name
  * email
  * languages
  * country
  * interests
  * hobbies
  * what they need help with
  * short bio

* In the **admin dashboard**, you can:

  * see all mentees and buddies
  * select a mentee
  * view the top matching buddies ranked by score

* If you enable **“Include AI explanation”**, the system uses Mistral to generate a short explanation describing why a particular buddy might be a good match.

### Screenshots

| Landing | Session & links | Matching dashboard |
|---------|------------------|---------------------|
| ![Landing](Screenshots/Landing-Page.png) | ![Session](Screenshots/Links%20Creation.png) | ![Dashboard](Screenshots/Matching%20Dashboard%20with%20AI%20integration.png) |

---

## How matching works

Matching happens in two stages.

### 1. Rule-based scoring (MVP)

The initial matching algorithm calculates a score based on overlapping attributes between a mentee and a buddy:

* shared languages
* shared interests
* shared hobbies
* shared support needs
* small bonus if both are from the same country

Each overlap contributes to a **weighted score**.
The buddies with the highest scores are returned as the top matches.

### 2. Optional AI enhancement (Mistral)

If a **Mistral API key** is configured, the system also generates **embeddings** for each profile. These embeddings allow the system to compare profiles using **vector similarity**, which captures relationships beyond exact keyword overlap.

The admin dashboard can also request a short **AI-generated explanation** describing why a mentee–buddy pair might work well.

If no API key is provided, the application still works fully using the rule-based matching system.

---

## Tech stack

**Backend**

* Python
* FastAPI
* MongoDB (PyMongo)
* Pydantic

I chose FastAPI because it is lightweight, easy to structure, and has good documentation.

**Frontend**

* React with TypeScript
* Vite
* React Router

The frontend is a simple single-page app with a few routes (landing page, session creation, forms, and admin dashboard).

**Optional AI**

* Mistral API for:

  * profile embeddings
  * AI-generated match explanations

The MVP is  without Mistral, but the AI features enhance matching and explainability.

---

## How to run it locally

You need a MongoDB connection string (I use the free tier of **MongoDB Atlas**) and optionally a **Mistral API key**.

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set:

```
MONGO_URI=your_mongodb_connection_string
MISTRAL_API_KEY=your_key_optional
```

Then start the backend:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open the URL Vite shows (usually):

```
http://localhost:5173
```

The frontend talks to the backend through a proxy during development.

See **RUN.md** for detailed setup and troubleshooting.

---

## Deploying so others can try it

I host the backend and frontend separately.

### 1. MongoDB

Use **MongoDB Atlas**:

* create a cluster
* create a database user
* allow network access
* copy the connection string into your backend environment variables

---

### 2. Backend (Render)

Create a new **Web Service**:

Root directory:

```
backend
```

Build command:

```
pip install -r requirements.txt
```

Start command:

```
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

Environment variables:

```
MONGO_URI
MISTRAL_API_KEY (optional)
CORS_ORIGINS=https://your-frontend-domain
```

---

### 3. Frontend (Vercel)

Import the repo and set:

Root directory:

```
frontend
```

Build command:

```
npm run build
```

Output directory:

```
dist
```

Environment variable:

```
VITE_API_URL=https://your-backend.onrender.com
```

Use the frontend URL as your live demo link in the README.

---

## Project structure

```
backend/
  app/
    main.py
    routers/
    services/
    models/

frontend/
  src/
    pages/
    api/
    types/
```

* **backend/** — FastAPI app with API routes, matching logic, and Mistral integration.
* **frontend/** — React app with pages for the landing screen, forms, and admin dashboard.

---

## Environment variables

### Backend

```
MONGO_URI
MONGO_DB_NAME (default: buddymatch)
MISTRAL_API_KEY (optional)
CORS_ORIGINS
```

### Frontend

```
VITE_API_URL
```

Only required in production.

---

## License

MIT.
