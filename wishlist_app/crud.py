from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from schemas import UserCreate, UserRead
from models import User

async def create_user(db: AsyncSession, user_data: UserCreate) -> User:
    new_user = User(username=user_data.username)
    db.add(new_user)
    await db.flush()
    await db.refresh(new_user)
    return new_user

async def get_all_users(db: AsyncSession) -> list[UserRead]:
    result = await db.execute(select(User))
    return result.scalars().all()