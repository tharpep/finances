from fastapi import APIRouter

router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.get("")
def list_accounts():
    pass


@router.get("/{account_id}")
def get_account(account_id: int):
    pass


@router.post("")
def create_account():
    pass


@router.patch("/{account_id}")
def update_account(account_id: int):
    pass


@router.delete("/{account_id}")
def delete_account(account_id: int):
    pass
