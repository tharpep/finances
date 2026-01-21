from fastapi import FastAPI

from app.routers import accounts, transactions, budgets, credit

app = FastAPI(title="Finances API", version="0.1.0")

# Routers
app.include_router(accounts.router)
app.include_router(transactions.router)
app.include_router(budgets.router)
app.include_router(credit.router)


@app.get("/health")
def health():
    return {"status": "ok"}
