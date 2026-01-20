from fastapi import FastAPI
from app.api.routes import books, reviews, auth
from app.db.base import Base
from app.db.session import engine

app = FastAPI(title="AI Book Management System")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(books.router, prefix="/books", tags=["Books"])
app.include_router(reviews.router, tags=["Reviews"])
