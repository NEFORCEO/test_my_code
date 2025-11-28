from typing import Annotated


from db.engine import engine, async_session
from db.base import Model

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
        
async def get_session():
    async with async_session() as session:
        yield session
        
SessonDep = Annotated[AsyncSession, Depends(get_session)]


