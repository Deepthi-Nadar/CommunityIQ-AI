# CommunityIQ AI — Backend (FastAPI)

## Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and set `MONGODB_URI` to your MongoDB Atlas connection string
(Database > Connect > Drivers in the Atlas UI).

## Run

```bash
uvicorn app.main:app --reload --port 8000
```

- API root: http://localhost:8000/
- Health check: http://localhost:8000/health
- Interactive docs: http://localhost:8000/docs

On startup, the app connects to MongoDB and creates these collections if they
don't exist yet: `users`, `sessions`, `datasets`, `chats`, `analyses`,
`predictions`, `reports`, `logs`, `alerts`.

## Structure

```
backend/
├── app/
│   ├── main.py           # FastAPI app, CORS, lifespan (DB connect/disconnect)
│   ├── core/
│   │   └── config.py     # Settings (env-driven)
│   ├── db/
│   │   └── mongodb.py    # Motor async client + collection bootstrap
│   ├── routers/
│   │   └── health.py     # /health endpoint
│   ├── models/           # (Pydantic schemas — added from Module 2 onward)
│   └── services/         # (business logic — added from Module 2 onward)
└── requirements.txt
```

## Auth endpoints (Module 2)

- `POST /auth/signup` — body: `{name, email, password, role}` → returns JWT + user
  - `role` is one of: `citizen`, `government_officer`, `ngo`, `admin`
- `POST /auth/login` — body: `{email, password}` → returns JWT + user
- `GET /auth/me` — requires `Authorization: Bearer <token>` header → returns
  the current user

Passwords are hashed with bcrypt (never stored in plaintext). Tokens are
signed HS256 JWTs, valid for `JWT_EXPIRE_MINUTES` (default 24h), configured
via `.env`.

**Important:** set a strong, random `JWT_SECRET_KEY` in `.env` before any
real deployment — the default in `.env.example` is a placeholder.

## Test instructions

1. Start the backend: `uvicorn app.main:app --reload --port 8000`
2. `curl http://localhost:8000/health` → should return
   `{"status": "ok", "app": "CommunityIQ AI API", "environment": "development"}`
3. Sign up a user:
   ```bash
   curl -X POST http://localhost:8000/auth/signup \
     -H "Content-Type: application/json" \
     -d '{"name":"Test User","email":"test@example.com","password":"password123","role":"citizen"}'
   ```
   → should return an `access_token` and `user` object.
4. Use the returned token to call the protected route:
   ```bash
   curl http://localhost:8000/auth/me -H "Authorization: Bearer <token>"
   ```
5. Start the frontend (`npm run dev` in `frontend/`), go to `/signup`,
   create an account, and confirm you land on `/dashboard` showing your
   name and role. Refresh the page — you should stay logged in.
