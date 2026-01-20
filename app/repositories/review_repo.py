from app.db.models import Review

class ReviewRepository:
    def __init__(self, db):
        self.db = db

    async def create(self, review):
        self.db.add(review)
        await self.db.commit()
        await self.db.refresh(review)
        return review
