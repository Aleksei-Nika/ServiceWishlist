from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from ..schemas import UserCreate, UserRead
from ..database import get_db
from ..crud import create_user, get_all_users

router = APIRouter(prefix='/users', tags=['Пользователи'])

# POST /users
@router.post('/', response_model=UserRead, status_code=201)
async def create_user_api(data: UserCreate, db: AsyncSession = Depends(get_db)):
    new_user = await create_user(db, data)
    return new_user

# GET /users
@router.get('/', response_model=List[UserRead])
async def get_all_users_api(db: AsyncSession = Depends(get_db)):
    users = await get_all_users(db)
    return users