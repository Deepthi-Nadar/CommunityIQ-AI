# CommunityIQ AI — Frontend (Next.js 15)

## Setup

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

Visit http://localhost:3000 — the home page pings `/api/health` on the backend
(proxied via `next.config.js` rewrites to `NEXT_PUBLIC_API_URL`) and shows a
connection status indicator.

## Stack

- Next.js 15 (App Router) + TypeScript
- Tailwind CSS (dark theme, glassmorphism, aurora background utilities pre-configured)
- Axios for API calls
- React Query (installed, ready for Module 3+ data fetching)
- Framer Motion (installed, ready for animated transitions)

## Structure

```
frontend/
├── app/
│   ├── layout.tsx     # root layout, dark theme + aurora bg
│   ├── page.tsx        # landing page / backend health check
│   └── globals.css     # Tailwind + glass-panel utility
├── next.config.js      # API rewrites to backend
├── tailwind.config.ts  # theme tokens (background, surface, accent, aurora)
└── package.json
```
