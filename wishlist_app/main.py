from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from .database import init_db
from .routers import users, items, wishlists

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(
    title='Wishlist API',
    description='RESTFul API для формирования вишлистов и бронирования подарков',
    version='1.0.1',
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

app.include_router(users.router)
app.include_router(items.router)
app.include_router(wishlists.router)

@app.get('/')
async def root():
    return {'message': 'Добропожаловать в сервис "Wishlist"'}