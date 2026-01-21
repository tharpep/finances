from fastapi import APIRouter

router = APIRouter(prefix="/credit", tags=["credit"])


@router.get("")
def list_credit_scores():
    pass


@router.post("")
def add_credit_score():
    pass
