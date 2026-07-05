from fastapi import APIRouter, Depends

from app.core.deps import get_current_user
from app.db.mongodb import get_db
from app.models.user import UserSignup, UserLogin, Token, UserOut
from app.services.auth_service import signup_user, login_user, _user_doc_to_out

router = APIRouter(prefix="/auth")


@router.post("/signup", response_model=Token)
async def signup(payload: UserSignup):
    db = get_db()
    return await signup_user(db, payload)


@router.post("/login", response_model=Token)
async def login(payload: UserLogin):
    db = get_db()
    return await login_user(db, payload)


@router.get("/me", response_model=UserOut)
async def me(current_user: dict = Depends(get_current_user)):
    return _user_doc_to_out(current_user)
