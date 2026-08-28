from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from ..schemas import WishlistCreate, WishlistRead
from ..database import get_db
from ..crud import create_wishlist, get_wishlist_by_id

router = APIRouter(prefix='/wishlists', tags=['Wishlists'])

# POST /wishlists
@router.post('/', response_model=WishlistRead, status_code=201)
async def create_wishlist_api(data: WishlistCreate, db: AsyncSession = Depends(get_db)):
    new_wishlist = await create_wishlist(db, data)
    return new_wishlist

# GET /wishlists/{wislist_id}
@router.get('/{wishlist_id}', response_model=WishlistRead, status_code=200)
async def get_wishlist_by_id_api(wishlist_id: int, db: AsyncSession = Depends(get_db)):
    wishlist = await get_wishlist_by_id(db, wishlist_id)
    return wishlist