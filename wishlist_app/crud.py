from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from sqlalchemy import select, exists
from fastapi import HTTPException
from .schemas import UserCreate, WishlistCreate, ItemCreate, ItemBook, UserAuthorization
from .models import User, Wishlist, Item
from .security.password import created_hash, verify_hash

# USER
async def create_user(db: AsyncSession, user_data: UserCreate) -> User:
    result = await db.execute(select(exists().where(User.username == user_data.username)))
    if result.scalar_one():
        raise HTTPException(status_code=400, detail=f'Пользователь с именем "{user_data.username}" существует')
    # result = await db.execute(select(exists().where(User.email == user_data.email)))
    # if result.scalar_one():
    #     raise HTTPException(status_code=400, detail=f'E-mail: {user_data.email} уже зарегестрирован')
    new_user = User(
        username=user_data.username,
        hashed_password=created_hash(user_data.password))
    db.add(new_user)
    await db.flush()
    await db.refresh(new_user)
    return new_user

async def authorization_user(db: AsyncSession, user_data:UserAuthorization) -> User:
    result = await db.execute(select().where(User.username == user_data.username))
    user = result.scalar_one_or_none()
    if (not user) or (not verify_hash(user.hashed_password, created_hash(user_data.password))):
        raise HTTPException(status_code=401, detail='Невернно введён логин или пароль')
    return user

async def get_all_users(db: AsyncSession) -> list[User]:
    result = await db.execute(select(User))
    return result.scalars().all()

#WISHLIST
async def create_wishlist(db: AsyncSession, wishlist_data: WishlistCreate) -> Wishlist:
    result = await db.execute(select(exists().where(User.id == wishlist_data.user_id)))
    if not result.scalar_one():
        raise HTTPException(status_code=404, detail='Пользователь не найден')
    result = await db.execute(select(exists().where(
        Wishlist.user_id == wishlist_data.user_id,
        Wishlist.title == wishlist_data.title
    )))
    if result.scalar_one():
        raise HTTPException(status_code=400, detail=f'У пользователя уже есть wishlist {wishlist_data.title}')
    new_wishlist = Wishlist(user_id=wishlist_data.user_id, title=wishlist_data.title)
    db.add(new_wishlist)
    await db.flush()
    await db.refresh(new_wishlist)
    return new_wishlist

async def get_wishlist_by_id(db: AsyncSession, wishlist_id: int) -> Wishlist:
    result = await db.execute(select(Wishlist).where(Wishlist.id == wishlist_id).options(selectinload(Wishlist.items)))
    wishlist = result.scalar_one_or_none()
    if not wishlist:
        raise HTTPException(status_code=404, detail='Wishlist не найден')
    return wishlist

#ITEM
async def create_item(db: AsyncSession, wishlist_id: int, item_data: ItemCreate) -> Item:
    result = await db.execute(select(exists().where(Wishlist.id == wishlist_id)))
    if not result.scalar_one():
        raise HTTPException(status_code=404, detail='Wishlist не найден')
    new_item = Item(
            title = item_data.title,
            price = item_data.price,
            wishlist_id = wishlist_id
        )
    db.add(new_item)
    await db.flush()
    await db.refresh(new_item)
    return new_item

async def book_item(db: AsyncSession, item_id: int, user_id: int) -> Item:
    result = await db.execute(select(exists().where(User.id == user_id)))
    if not result.scalar_one():
        raise HTTPException(status_code=404, detail='Пользователь не найден')
    result = await db.execute(select(Item).where(Item.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail='Подарок не найден')
    if item.is_booked:
        raise HTTPException(status_code=400, detail='Подарок уже забронирован')
    item.booked_by_user_id = user_id
    item.is_booked = True
    await db.flush()
    await db.refresh(item)
    return item

async def delete_item(db: AsyncSession, item_id: int) -> None:
    result = await db.execute(select(Item).where(Item.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Подарок не найден")
    await db.delete(item)
    await db.flush()
    