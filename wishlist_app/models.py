from .database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, ForeignKey, Boolean
from datatime import datetime

class User(Base):
    __tablename__ = 'users'

    # поля
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    username: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    # email: Mapped[str] = mapped_column(String, unique=True, nullamle=False)
    hashed_password: Mapped[str] = mapped_column(String, nullable=False)

    # связи
    wishlists: Mapped[list['Wishlist']] = relationship('Wishlist', back_populates='user', lazy='selectin')
    items: Mapped[list['Item']] = relationship('Item', back_populates='user', lazy='selectin')
    sessions: Mapped[list['Session']] = relationship('Session', back_populates='user', lazy='selectin')
    
class Session(Base):
    __tablename__ = 'sessions'
    
    # поля
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id'), nullable=False)
    hashed_refresh_token: Mapped[str] = mapped_column(String, nullable=False) 
            
    # связи
    user = Mapped['User'] = relationship('User', back_populates='sessions', lazy='selectin')


class Wishlist(Base):
    __tablename__ = 'wishlists'

    # поля
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id'), nullable=False)

    # связи
    user: Mapped['User'] = relationship('User', back_populates='wishlists', lazy='selectin')
    items: Mapped[list['Item']] = relationship('Item', back_populates='wishlist', lazy='selectin')


class Item(Base):
    __tablename__ = 'items'

    # поля
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    price: Mapped[int] = mapped_column(Integer, nullable=True)
    is_booked: Mapped[bool] = mapped_column(Boolean, default=False)
    wishlist_id: Mapped[int] = mapped_column(Integer, ForeignKey('wishlists.id'), nullable=False)
    booked_by_user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id'), nullable=True)

    # связи
    wishlist: Mapped['Wishlist'] = relationship('Wishlist', back_populates='items', lazy='selectin')
    user: Mapped['User'] = relationship('User', back_populates='items', lazy='selectin')