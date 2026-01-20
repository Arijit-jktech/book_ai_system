from sqlalchemy import select
from app.db.models import Book


class BookRepository:
    def __init__(self, db):
        self.db = db

    async def create(self, book: Book):
        self.db.add(book)
        await self.db.commit()
        await self.db.refresh(book)
        return book

    async def get_by_id(self, book_id: int):
        result = await self.db.execute(
            select(Book).where(Book.id == book_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self):
        result = await self.db.execute(select(Book))
        return result.scalars().all()
