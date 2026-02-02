"""Article service for business logic."""
from typing import Optional, List, Tuple
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, func, desc
from app.models.article import Article
from app.core.exceptions import ArticleNotFoundException
import uuid


class ArticleService:
    """Service for article operations."""

    @staticmethod
    async def create_article(
        db: AsyncSession,
        title: str,
        content: str,
        source: str,
        summary: Optional[str] = None,
        source_url: Optional[str] = None,
        category: str = "general",
        tags: Optional[List[str]] = None,
        is_featured: bool = False,
        seo_title: Optional[str] = None,
        seo_description: Optional[str] = None,
        seo_keywords: Optional[List[str]] = None
    ) -> Article:
        """Create a new article."""
        article = Article(
            id=str(uuid.uuid4()),
            title=title,
            content=content,
            summary=summary,
            source=source,
            source_url=source_url,
            category=category,
            tags=tags or [],
            is_active=True,
            is_featured=is_featured,
            view_count=0,
            share_count=0,
            like_count=0,
            seo_title=seo_title,
            seo_description=seo_description,
            seo_keywords=seo_keywords or []
        )
        db.add(article)
        await db.commit()
        await db.refresh(article)
        return article

    @staticmethod
    async def get_article_by_id(
        db: AsyncSession,
        article_id: str
    ) -> Optional[Article]:
        """Get article by ID."""
        result = await db.execute(
            select(Article).where(
                and_(
                    Article.id == article_id,
                    Article.is_active == True
                )
            )
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_articles(
        db: AsyncSession,
        category: Optional[str] = None,
        is_featured: Optional[bool] = None,
        source: Optional[str] = None,
        limit: int = 20,
        offset: int = 0
    ) -> Tuple[List[Article], int]:
        """
        Get articles with filtering and pagination.
        Returns (articles, total).
        """
        # Build query
        query = select(Article).where(Article.is_active == True)

        # Add filters
        if category:
            query = query.where(Article.category == category)
        if is_featured is not None:
            query = query.where(Article.is_featured == is_featured)
        if source:
            query = query.where(Article.source == source)

        # Get total count
        count_query = select(func.count()).select_from(query.alias())
        total_result = await db.execute(count_query)
        total = total_result.scalar() or 0

        # Add ordering and pagination
        query = query.order_by(desc(Article.created_at)).limit(limit).offset(offset)

        result = await db.execute(query)
        articles = result.scalars().all()

        return list(articles), total

    @staticmethod
    async def increment_view_count(
        db: AsyncSession,
        article_id: str
    ) -> Article:
        """Increment article view count."""
        article = await ArticleService.get_article_by_id(db, article_id)
        if not article:
            raise ArticleNotFoundException(article_id)

        article.view_count += 1
        await db.commit()
        await db.refresh(article)
        return article

    @staticmethod
    async def get_featured_articles(
        db: AsyncSession,
        limit: int = 5
    ) -> List[Article]:
        """Get featured articles."""
        result = await db.execute(
            select(Article)
            .where(
                and_(
                    Article.is_active == True,
                    Article.is_featured == True
                )
            )
            .order_by(desc(Article.view_count))
            .limit(limit)
        )
        return list(result.scalars().all())

    @staticmethod
    async def get_categories(
        db: AsyncSession
    ) -> List[str]:
        """Get list of unique categories."""
        result = await db.execute(
            select(Article.category)
            .where(Article.is_active == True)
            .distinct()
            .order_by(Article.category)
        )
        return [row[0] for row in result.all()]

    @staticmethod
    async def update_article(
        db: AsyncSession,
        article_id: str,
        **kwargs
    ) -> Article:
        """Update article (admin function)."""
        result = await db.execute(
            select(Article).where(Article.id == article_id)
        )
        article = result.scalar_one_or_none()
        
        if not article:
            raise ArticleNotFoundException(article_id)

        # Update fields
        for key, value in kwargs.items():
            if hasattr(article, key) and value is not None:
                setattr(article, key, value)

        await db.commit()
        await db.refresh(article)
        return article

    @staticmethod
    async def delete_article(
        db: AsyncSession,
        article_id: str
    ) -> bool:
        """Delete article (admin function)."""
        result = await db.execute(
            select(Article).where(Article.id == article_id)
        )
        article = result.scalar_one_or_none()
        
        if not article:
            raise ArticleNotFoundException(article_id)

        await db.delete(article)
        await db.commit()
        return True

    @staticmethod
    async def search_articles(
        db: AsyncSession,
        search_query: str,
        limit: int = 20
    ) -> List[Article]:
        """Search articles by title or content."""
        search_pattern = f"%{search_query}%"
        
        result = await db.execute(
            select(Article)
            .where(
                and_(
                    Article.is_active == True,
                    (
                        Article.title.ilike(search_pattern) |
                        Article.content.ilike(search_pattern) |
                        Article.summary.ilike(search_pattern)
                    )
                )
            )
            .order_by(desc(Article.view_count))
            .limit(limit)
        )
        return list(result.scalars().all())


# Global article service instance
article_service = ArticleService()
