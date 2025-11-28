from sqlalchemy import select
from db.engine import async_session
from db.models import Register

from fastapi import HTTPException, status

async def save(username: str, token: str, balance: int = 0):
    async with async_session() as db:
        one_user = await db.execute(select(Register).where(Register.username == username))
        result = one_user.scalar_one_or_none()
        if result:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Пользователь с таким именем уже существует"
            )
        
        register_user = Register(username=username, token=token, balance=balance)
        db.add(register_user)
        await db.commit()
        await db.refresh(register_user)
        return {
            "status_code": 200,
            "token": token,
            "balance": balance
        }
        