from fastapi import APIRouter, Depends, Request, Response
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from ..schemas import UserCreate, UserRead, UserAuthorization
from ..database import get_db
from ..crud import create_user, get_all_users, authorization_user

router = APIRouter(prefix='/users', tags=['Пользователи'])

# POST /users
@router.post('/users', response_model=UserRead, status_code=201)
async def create_user_api(data: UserCreate, db: AsyncSession = Depends(get_db)):
    new_user = await create_user(db, data)
    return new_user

# GET /users
@router.get('/users', response_model=List[UserRead])
async def get_all_users_api(db: AsyncSession = Depends(get_db)):
    users = await get_all_users(db)
    return users

# POST /login
@router.post('/login', response_model=UserRead, status_code=200)
async def login_user_api(
    data: UserAuthorization,
    request: Request,
    response: Response,
    db: AsyncSession = Depends(get_db)):
        user = await authorization_user(db, data)
        
        return user