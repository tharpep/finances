from fastapi import APIRouter

router = APIRouter(prefix="/budgets", tags=["budgets"])


@router.get("")
def list_budgets():
    pass


@router.get("/{budget_id}")
def get_budget(budget_id: int):
    pass


@router.post("")
def create_budget():
    pass


@router.patch("/{budget_id}")
def update_budget(budget_id: int):
    pass


@router.delete("/{budget_id}")
def delete_budget(budget_id: int):
    pass
