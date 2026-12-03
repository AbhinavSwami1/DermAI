# DermAI frontend

React, TypeScript, Vite and Tailwind CSS.

## Run
```
npm install
npm run dev        # http://localhost:5173
npm run build      # type check and production build
```
The API address is read from `VITE_API_BASE_URL` (default `http://127.0.0.1:8001/api/v1`). Start the backend first; see the repository README.

## Structure
- `src/Root.tsx`: landing, login and register before sign-in; the application after sign-in
- `src/App.tsx`: signed-in application shell, analysis and result screens
- `src/components/`: landing, login, register, history, compare, dashboards, users and roles, notifications, report export, case notes
- `src/api/client.ts`: all requests to the backend
