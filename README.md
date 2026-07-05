# CommunityIQ AI — Decision Intelligence Platform for Smarter Communities

Enterprise SaaS platform: Next.js frontend + FastAPI backend + MongoDB Atlas + Google Gemini AI.

## Status

- Module 1 — Project Initialization ✅
- Module 2 — Authentication (JWT + roles) ✅

**Module 1** set up:
- Frontend: Next.js 15 (App Router) + TypeScript + Tailwind CSS
- Backend: FastAPI + CORS + base health-check API
- Database: MongoDB Atlas connection scaffold + initial collections
- GitHub workflow instructions

**Module 2** added:
- Backend: `/auth/signup`, `/auth/login`, `/auth/me` — JWT auth, bcrypt password
  hashing, role-based access (`citizen`, `government_officer`, `ngo`, `admin`)
- Frontend: Login page, Signup page (with role picker), an `AuthContext` that
  persists the session (token in `localStorage`, hydrated on load via
  `/auth/me`), and a protected `/dashboard` placeholder that redirects to
  `/login` if unauthenticated

> Note: this zip always contains the **full cumulative project** — every
> module included so far — so you never need to merge zips manually. Just
> unzip and commit.

## Repo layout

```
CommunityIQ-AI/
├── frontend/           # Next.js 15 app
├── backend/            # FastAPI app
├── GIT_INSTRUCTIONS.md # How to push this to your GitHub repo
└── README.md
```

## Next steps (upcoming modules)

| Module | Name |
|---|---|
| 2 | Authentication (JWT + roles) |
| 3 | Dashboard core |
| 4 | AI chat (Gemini) |
| 5 | File upload + data processing |
| 6 | Analytics + prediction engine |
| 7 | AI report generation |
| 8 | Admin control panel |
| 9 | Notifications |
| 10 | Final polish + deployment |

See `frontend/README.md` and `backend/README.md` for setup/run instructions for this module.
