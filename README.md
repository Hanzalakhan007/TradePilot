# TradePilot

TradePilot is a full-stack trading automation platform built around a multi-service architecture. It combines a web dashboard, a public landing page, broker integrations, AI-assisted market workflows, news and sentiment processing, backtesting support, and bot orchestration.

Live site: https://tradepilotofficial.xyz/

> Note: This public repository is prepared for review purposes only. Proprietary bot strategy and backtesting logic has been replaced with public-safe placeholders, while the application structure, service architecture, integrations, UI, and supporting workflows remain available for review.

## Overview

TradePilot is designed as a production-style trading system with separate services for user-facing workflows, trading execution, NLP processing, and AI-assisted analysis. The project demonstrates backend service design, frontend product development, broker API integration, Dockerized deployment, and portfolio-safe handling of confidential trading logic.

## Key Features

- Multi-service backend with API gateway, trading service, NLP service, and agent service
- React dashboard for trading workflows, analytics, bot management, backtesting, and trade journal views
- Next.js landing page for the public TradePilot website
- Broker integration layer for exchange and forex broker adapters
- AI-assisted trade explanation and guardrail workflows
- News collection, parsing, and sentiment processing
- Docker Compose setup for local and production-style orchestration
- Architecture documentation and diagrams under `docs/`
- Public-safe sample charts, logs, reports, and mock data for portfolio review

## Architecture

| Path | Purpose | Stack |
| --- | --- | --- |
| `frontend/` | Main TradePilot dashboard | React, Vite, TypeScript |
| `landing-page/` | Public marketing website | Next.js, TypeScript |
| `gateway-service/` | Authentication, API gateway, proxy routes, WebSocket orchestration | Node.js, Express, MongoDB, Redis |
| `trading-service/` | Bot registry, broker adapters, backtesting APIs, trade execution workers | Python, FastAPI |
| `nlp-service/` | News scraping, parsing, and sentiment APIs | Python, FastAPI |
| `agent-service/` | AI guardrails and trade explanation APIs | Python, FastAPI |
| `proxy/` | Reverse proxy configuration | Nginx |
| `docs/` | Architecture diagrams, reports, and project documentation | Markdown, Mermaid, SVG |
| `charts/` | Public sample chart assets and mock trade data | JSON, images |

## Tech Stack

- Frontend: React, Vite, TypeScript, Tailwind CSS
- Landing page: Next.js, TypeScript
- Backend gateway: Node.js, Express
- Python services: FastAPI
- Data and messaging: MongoDB, Redis
- Infrastructure: Docker, Docker Compose, Nginx
- Trading integrations: broker adapter pattern for crypto and forex workflows
- AI/NLP workflows: sentiment processing, news parsing, trade explanation, and guardrails

## Quick Start

### 1. Configure environment variables

Copy the root environment template:

```bash
cp .env.example .env
```

Fill the required values in `.env`, including:

- `JWT_SECRET`
- `ENCRYPTION_KEY`
- `GOOGLE_CLIENT_ID`
- Broker credentials when broker execution is enabled
- MongoDB and Redis connection values when running outside Docker

Each service also includes its own `.env.example` where service-specific configuration is required.

### 2. Start the backend stack

```bash
docker compose up --build
```

### 3. Run the main frontend

```bash
cd frontend
npm install
npm run dev
```

### 4. Run the landing page

```bash
cd landing-page
npm install
npm run dev
```

## Useful Commands

```bash
# Gateway service
cd gateway-service
npm install
npm run dev

# Main frontend
cd frontend
npm install
npm run lint
npm run build

# Landing page
cd landing-page
npm install
npm run build

# Python tests
pytest
```

## Security And Confidentiality

- Real secrets must stay in `.env`, `.env.production`, deployment secret storage, or cloud secret managers.
- Do not commit broker credentials, API keys, database passwords, JWT secrets, or encryption keys.
- Proprietary trading strategies and backtesting logic are intentionally excluded from this public version.
- Public reports, logs, charts, and sample data are retained only where suitable for portfolio review.
- The original private development history is not included in this public repository.

## Project Notes

This repository is intended to show the engineering, architecture, and product work behind TradePilot without disclosing private strategy logic. The live website is available at:

https://tradepilotofficial.xyz/
