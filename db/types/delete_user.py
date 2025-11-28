
from sqlalchemy import select
import config
from db.models import Register
from db.engine import async_session

from fastapi import HTTPException, status

async def delete_user(password: str, username: str):
    async with async_session() as db:
        delete_users = await db.execute(select(Register).where(Register.username == username))
        result = delete_users.scalar_one_or_none()
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Пользователя нет в базе данных"
            )
        if password != config.PASSWORD:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Неверный пароль"
            )
        await db.delete(result)
        await db.commit()
        return {
            "status_code": 200,
            "message": "Пользователь был успешно удален"
        }