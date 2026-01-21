from fastapi import APIRouter

router = APIRouter(prefix="/transactions", tags=["transactions"])


@router.get("")
def list_transactions():
    pass


@router.get("/{transaction_id}")
def get_transaction(transaction_id: int):
    pass


@router.post("")
def create_transaction():
    pass


@router.patch("/{transaction_id}")
def update_transaction(transaction_id: int):
    pass


@router.delete("/{transaction_id}")
def delete_transaction(transaction_id: int):
    pass
