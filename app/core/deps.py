from app.core.database import SessionLocal

async def get_db():
    async with SessionLocal() as db:
        try:    
            yield db
            await db.commit()
        except Exception as e:
            await db.rollback()
            raise e
    

