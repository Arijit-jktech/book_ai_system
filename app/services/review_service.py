from app.db.models import Review
from app.repositories.review_repo import ReviewRepository

class ReviewService:
    def __init__(self, db):
        self.repo = ReviewRepository(db)

    async def add_review(self, book_id: int, user_id: int, data):
        review = Review(
            book_id=book_id,
            user_id=user_id,
            review_text=data.review_text,
            rating=data.rating
        )
        return await self.repo.create(review)
