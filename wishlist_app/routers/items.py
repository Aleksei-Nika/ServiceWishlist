from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from ..schemas import ItemCreate, ItemBook, ItemRead
from ..database import get_db
from ..crud import create_item, book_item, delete_item

router = APIRouter(tags=['Подарки'])

# POST /wishlists/{wishlist_id}/items
@router.post('/wishlists/{wishlist_id}/items', response_model=ItemRead, status_code=201)
async def create_item_api(data: ItemCreate, wishlist_id: int, db: AsyncSession = Depends(get_db)):
    new_item = await create_item(db, wishlist_id, data)
    return new_item

# PATCH /items/{item_id}/book
@router.patch('/items/{item_id}/book', response_model=ItemRead, status_code=200)
async def booked_item_api(user_id: ItemBook, item_id: int, db: AsyncSession = Depends(get_db)):
    item = await book_item(db, item_id, user_id.user_id)
    return item

# DELETE /items/{item_id}
@router.delete('/items/{item_id}', status_code=204)
async def delete_item_api(item_id: int, db: AsyncSession = Depends(get_db)):
    await delete_item(db, item_id)