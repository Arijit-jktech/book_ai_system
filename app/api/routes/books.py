from fastapi import APIRouter
from app.schemas.book import BookCreate
from app.db.session import AsyncSessionLocal
from app.services.book_service import BookService
from fastapi import Depends
from app.core.security import oauth2_scheme

router = APIRouter()

@router.post("/")
async def add_book(
    book: BookCreate,
    token: str = Depends(oauth2_scheme)):
    async with AsyncSessionLocal() as db:
        return await BookService(db).create_book(book)

