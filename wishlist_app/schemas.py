from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class UserCreate(BaseModel):
    username: str = Field(..., min_length=1, max_length=20, description='Имя пользователя')

class UserRead(BaseModel):
    id: int = Field(..., description='ID пользователя')
    username: str = Field(..., description='Имя пользователя')

    model_config = ConfigDict(from_attributes=True)

class ItemCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=20, description='Название подарка')
    price: Optional[int] = Field(None, gt=0, description='Цена подарка')

class ItemRead(BaseModel):
    id: int = Field(..., description='ID подарка')
    title: str = Field(..., description='Название подарка')
    price: Optional[int] = Field(None, description='Цена подарка')
    is_booked: bool = Field(..., description='Подарок забронирован?')
    booked_by_user_id: Optional[int] = Field(..., description='ID пользователя забронировавшего подарок')

    model_config = ConfigDict(from_attributes=True)

class ItemBook(BaseModel):
    user_id: int = Field(..., description='ID пользователя забронировавшего подарок')

class WishlistCreate(BaseModel):
    pass

    