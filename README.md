# TradePilot

TradePilot is a multi-service trading automation platform with a React app, a marketing landing page, an API gateway, and Python services for NLP, trading, and agent workflows.

## Services

| Path | Purpose | Stack |
| --- | --- | --- |
| `frontend/` | Main TradePilot web app | React, Vite, TypeScript |
| `landing-page/` | Public marketing site | Next.js, TypeScript |
| `gateway-service/` | Auth, API gateway, proxying, WebSocket orchestration | Node.js, Express, MongoDB, Redis |
| `nlp-service/` | News collection, parsing, and sentiment APIs | Python, FastAPI |
| `trading-service/` | Bot management, broker adapters, backtesting, execution workers | Python, FastAPI |
| `agent-service/` | AI guardrails and trade explanation APIs | Python, FastAPI |
| `proxy/` | Nginx proxy config | Nginx |

## Requirements

- Docker and Docker Compose
- Node.js 20+ for local frontend and gateway development
- Python 3.11+ for local Python service development
- MongoDB and Redis when running services outside Docker

## Quick Start

1. Copy the environment template:

   ```bash
   cp .env.example .env
   ```

2. Fill required values in `.env`, especially:

   - `JWT_SECRET`
   - `ENCRYPTION_KEY`
   - `GOOGLE_CLIENT_ID`
   - broker credentials such as `OANDA_API_KEY` when broker mode is enabled

3. Start the backend stack:

   ```bash
   docker compose up --build
   ```

4. Run the frontend app:

   ```bash
   cd frontend
   npm install
   npm run dev
   ```

5. Run the landing page:

   ```bash
   cd landing-page
   npm install
   npm run dev
   ```

## Useful Commands

```bash
# Gateway
cd gateway-service && npm install && npm run dev

# Frontend
cd frontend && npm run lint && npm run build

# Landing page
cd landing-page && npm run build

# Python tests
pytest
```

## Repository Hygiene

- Real secrets must stay in `.env`, `.env.production`, or deployment secret storage. Do not commit them.
- Proprietary bot strategy and backtesting logic is intentionally replaced with public-safe placeholders in this repository.
- Public reports, sample logs, and chart/data artifacts are kept for portfolio review.
- Model files and local AI/editor folders are ignored.
- Keep lockfiles committed for reproducible Node.js installs.
- Keep architecture and project documentation under `docs/`; local planning artifacts belong under `docs/superpowers/` and are ignored.
