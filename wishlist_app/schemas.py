from pydantic import BaseModel, ConfigDict, Field, model_validator
from typing import List, Optional

# User schemas
class UserCreate(BaseModel):
    username: str = Field(..., min_length=1, max_length=20, description='Имя пользователя')
    #email: str = Field(..., description='пароль')
    password: str = Field(..., min_length=6, description='пароль')
    repeat_password: str = Field(..., min_length=6, description='пароль')
    
    @model_validator(mode='after')
    def check_password(self) -> 'UserCreate':
        if self.password != self.repeat_password:
            raise ValueError('Пароли не совпадают')
        return self

class UserAuthorization(BaseModel):
    username: str = Field(..., min_length=1, max_length=20, description='Имя пользователя')
    password: str = Field(..., min_length=6, description='пароль') 

class UserRead(BaseModel):
    id: int = Field(..., description='ID пользователя')
    username: str = Field(..., description='Имя пользователя')

    model_config = ConfigDict(from_attributes=True)

# Item schemas
class ItemCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=20, description='Название подарка')
    price: Optional[int] = Field(None, gt=0, description='Цена подарка')

class ItemRead(BaseModel):
    id: int = Field(..., description='ID подарка')
    title: str = Field(..., description='Название подарка')
    price: Optional[int] = Field(None, description='Цена подарка')
    is_booked: bool = Field(..., description='Подарок забронирован?')
    booked_by_user_id: Optional[int] = Field(None, description='ID пользователя забронировавшего подарок')

    model_config = ConfigDict(from_attributes=True)

class ItemBook(BaseModel):
    user_id: int = Field(..., description='ID пользователя забронировавшего подарок')

# Wishlist schemas
class WishlistCreate(BaseModel):
    user_id: int = Field(..., description='ID владельца wishlist')
    title: str = Field(..., min_length=1, max_length=20, description='Название wishlist')
    
class WishlistRead(BaseModel):
    id: int = Field(..., description='ID wishlist')
    title: str = Field(..., description='Название wishlist')
    user_id: int = Field(..., description='ID владельца wishlist')
    items: Optional[List[ItemRead]] = Field([], description='Список подарков')
    
    model_config = ConfigDict(from_attributes=True)

    