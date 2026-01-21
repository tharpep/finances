# Finances

Personal financial tracking platform. Aggregates accounts, manages budgets, and monitors credit.

## Features

- Account management (manual entry for checking, savings, cash, Venmo, PayPal)
- Transaction tracking with categories
- Budget creation and monitoring
- Credit score history
- Notifications and AI-powered insights (planned)
- Schwab Trader API integration (planned)

## Tech Stack

- Backend: FastAPI (Python)
- Frontend: Next.js
- Database: PostgreSQL (Neon) / SQLite (dev)
- Infrastructure: Docker, Google Cloud Run

## Development

### Prerequisites

- Python 3.11+
- Node.js 18+
- Docker (optional)
- Poetry

### Backend

```bash
cd backend
poetry install
poetry run uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Docker

```bash
docker-compose up
```

## API

Base URL: `http://localhost:8000`

- `GET /health` - Service health check
- `GET /accounts` - List accounts
- `POST /accounts` - Create account
- `GET /transactions` - List transactions
- `POST /transactions` - Create transaction
- `GET /budgets` - List budgets
- `POST /budgets` - Create budget

## License

Private
