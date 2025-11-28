
from sqlalchemy import select
from db.engine import async_session
from db.models import Register

async def get_all_users():
    async with async_session() as db:
        users_all = await db.execute(select(Register))
        return users_all.scalars().all()