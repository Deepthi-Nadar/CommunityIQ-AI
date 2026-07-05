from datetime import datetime, timezone

from fastapi import HTTPException, status

from app.core.security import hash_password, verify_password, create_access_token
from app.models.user import UserSignup, UserLogin, UserOut, Token


def _user_doc_to_out(user_doc: dict) -> UserOut:
    return UserOut(
        id=str(user_doc["_id"]),
        name=user_doc["name"],
        email=user_doc["email"],
        role=user_doc["role"],
        created_at=user_doc["created_at"],
    )


async def signup_user(db, payload: UserSignup) -> Token:
    existing = await db.users.find_one({"email": payload.email})
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An account with this email already exists",
        )

    user_doc = {
        "name": payload.name,
        "email": payload.email,
        "hashed_password": hash_password(payload.password),
        "role": payload.role.value,
        "created_at": datetime.now(timezone.utc),
    }
    result = await db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id

    token = create_access_token({"sub": str(user_doc["_id"]), "role": user_doc["role"]})
    return Token(access_token=token, user=_user_doc_to_out(user_doc))


async def login_user(db, payload: UserLogin) -> Token:
    invalid_credentials = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid email or password",
    )

    user_doc = await db.users.find_one({"email": payload.email})
    if not user_doc:
        raise invalid_credentials

    if not verify_password(payload.password, user_doc["hashed_password"]):
        raise invalid_credentials

    token = create_access_token({"sub": str(user_doc["_id"]), "role": user_doc["role"]})
    return Token(access_token=token, user=_user_doc_to_out(user_doc))
