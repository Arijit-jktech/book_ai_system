from fastapi import APIRouter
from app.schemas.review import ReviewCreate
from app.db.session import AsyncSessionLocal
from app.services.review_service import ReviewService

router = APIRouter()

@router.post("/books/{book_id}/reviews")
async def add_review(book_id: int, review: ReviewCreate):
    async with AsyncSessionLocal() as db:
        return await ReviewService(db).add_review(
            book_id=book_id,
            user_id=1,
            data=review
        )
