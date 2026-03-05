# Publishing BuddyMatch on GitHub (for recruiters)

## 1. Before you push — checklist

- [ ] **No secrets in the repo**  
  Confirm `.env` is never committed (it’s in `.gitignore`). Only `.env.example` (no real keys) should be in the repo.

- [ ] **README**  
  Replace the "Live demo" placeholder with your real app URL once deployed, or remove that line until you have one.

- [ ] **Optional:** Run `git status` and skim the list. If you see `backend/.env` or `node_modules`, do **not** add them.

---

## 2. Create the repo and push

1. **Create a new repo on GitHub**  
   Go to [github.com/new](https://github.com/new).  
   - Repository name: e.g. `BuddyMatch` or `buddymatch`.  
   - Description: e.g. `Full-stack mentee–buddy matching app (FastAPI, React, MongoDB, Mistral)`.  
   - Choose **Public**.  
   - Do **not** add a README, .gitignore, or license (you already have them).

2. **Push your code** (from your project folder):

   ```bash
   cd "c:\Users\Samer B\Desktop\Buddy-Match"
   git init
   git add .
   git status   # double-check: no .env, no .venv, no node_modules
   git commit -m "Initial commit: BuddyMatch full-stack app"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```

   Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your GitHub username and repo name.

---

## 3. After pushing — make it easy for recruiters

- **Repo description**  
  Edit the short description under the repo name (e.g. “Mentee–buddy matching app • FastAPI, React, MongoDB, Mistral”).

- **Topics**  
  Add topics/tags: e.g. `react`, `fastapi`, `mongodb`, `typescript`, `full-stack`, `mistral`.

- **Live demo**  
  In README, add the link to your deployed app (Vercel + Render or similar). If not deployed yet, you can write: “Live demo coming soon” or remove the Live demo section until it’s ready.

- **Pin the repo**  
  On your GitHub profile, pin BuddyMatch so it appears at the top of your repos.

---

## 4. What recruiters usually look at

| Item | Why it matters |
|------|----------------|
| **README** | First thing they open. Clear intro, what it does, tech stack, how to run. |
| **Screenshots** | Quick sense of the UI without running the app. |
| **Live demo** | They can try the app in one click. |
| **Code structure** | `backend/`, `frontend/`, clear separation. |
| **No .env committed** | Shows you know not to commit secrets. |

---

## 5. Optional: deploy so the “Live demo” link works

- **Frontend:** Vercel (connect the GitHub repo, root = `frontend`, build = `npm run build`, output = `dist`). Set `VITE_API_URL` to your backend URL.
- **Backend:** Render or Railway (root = `backend`, start = `uvicorn app.main:app --host 0.0.0.0 --port $PORT`). Set `MONGO_URI`, `CORS_ORIGINS`, and optionally `MISTRAL_API_KEY`.
- **MongoDB:** Keep using Atlas; put the connection string only in the backend’s env on Render/Railway, never in the repo.

Once both are deployed, put the frontend URL in the README “Live demo” section.
