from db.types.get_all_users import get_all_users
from db.types.generate_token import generate_token
from db.types.save_token import save
from db.types.delete_user import delete_user
from schemas.schemas import PostUserSchema, DeleteUserSchema
from fastapi import APIRouter


router = APIRouter(tags=['TEST'], prefix="/test")


@router.get('/db')
async def get_users():
    return await get_all_users()

@router.post('/new_user', response_model=PostUserSchema)
async def type_users(username: str):
    token = await generate_token()
    return await save(username=username, token=token)

@router.delete("/user", response_model=DeleteUserSchema)
async def deleter_user(password: str, username: str):
    return await delete_user(password=password, username=username)