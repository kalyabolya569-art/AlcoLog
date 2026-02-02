"""Initialize database with tables."""
import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.database import engine
from app.models.base import BaseModel
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def init_db():
    """Initialize database tables."""
    logger.info("Creating database tables...")
    
    async with engine.begin() as conn:
        await conn.run_sync(BaseModel.metadata.create_all)
    
    logger.info("✓ Database tables created successfully!")
    
    # Check if tables exist
    from sqlalchemy import text
    async with engine.begin() as conn:
        result = await conn.execute(text("SELECT tablename FROM pg_tables WHERE schemaname='public'"))
        tables = [row[0] for row in result]
        logger.info(f"✓ Created tables: {', '.join(tables)}")


if __name__ == "__main__":
    asyncio.run(init_db())
