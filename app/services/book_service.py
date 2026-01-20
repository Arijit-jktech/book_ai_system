from fastapi import HTTPException
from app.db.models import Book
from app.repositories.book_repo import BookRepository
from app.services.ai_service import generate_summary


class BookService:
    def __init__(self, db):
        self.repo = BookRepository(db)

    async def create_book(self, data):
        # Safe AI call
        try:
            summary = await generate_summary(data.title)
        except Exception:
            summary = "Summary could not be generated"

        book = Book(
            **data.dict(),
            summary=summary
        )
        return await self.repo.create(book)

    async def get_book(self, book_id: int):
        book = await self.repo.get_by_id(book_id)
        if not book:
            raise HTTPException(
                status_code=404,
                detail="Book not found"
            )
        return book

    async def get_all_books(self):
        return await self.repo.get_all()

