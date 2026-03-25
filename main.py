from fastapi import FastAPI

from database import engine, LocalSession, Base
from schemas import CategoryCreate, NewsCreate
import crud


app = FastAPI()


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.post("/categories/")
async def create_category(data: CategoryCreate):
    async with LocalSession() as db:
        return await crud.create_category(data, db)


@app.get("/categories/")
async def get_categories():
    async with LocalSession() as db:
        return await crud.get_categories(db)


@app.get("/categories/{category_id}")
async def get_category(category_id: int):
    async with LocalSession() as db:
        return await crud.get_category(category_id, db)


@app.put("/categories/{category_id}")
async def update_category(category_id: int, data: CategoryCreate):
    async with LocalSession() as db:
        return await crud.update_category(category_id, data, db)


@app.delete("/categories/{category_id}")
async def delete_category(category_id: int):
    async with LocalSession() as db:
        return await crud.delete_category(category_id, db)


@app.post("/news/")
async def create_news(data: NewsCreate):
    async with LocalSession() as db:
        return await crud.create_news(data, db)


@app.get("/news/")
async def get_news():
    async with LocalSession() as db:
        return await crud.get_news(db)


@app.get("/news/{news_id}")
async def get_single_news(news_id: int):
    async with LocalSession() as db:
        return await crud.get_single_news(news_id, db)


@app.put("/news/{news_id}")
async def update_news(news_id: int, data: NewsCreate):
    async with LocalSession() as db:
        return await crud.update_news(news_id, data, db)


@app.delete("/news/{news_id}")
async def delete_news(news_id: int):
    async with LocalSession() as db:
        return await crud.delete_news(news_id, db)

