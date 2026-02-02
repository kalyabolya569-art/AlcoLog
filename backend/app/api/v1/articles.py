"""Article management endpoints."""
from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from app.database import get_db
from app.schemas.article import (
    ArticleCreateSchema,
    ArticleUpdateSchema,
    ArticleResponseSchema,
    ArticleListSchema,
    ArticleViewSchema
)
from app.services.article_service import article_service
from app.api.v1.dependencies import get_current_user, get_current_user_optional
from app.models.user import User

router = APIRouter()


@router.get("/", response_model=ArticleListSchema)
async def get_articles(
    category: Optional[str] = Query(None, description="Filter by category"),
    featured: Optional[bool] = Query(None, description="Filter featured articles"),
    source: Optional[str] = Query(None, description="Filter by source"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
    db: AsyncSession = Depends(get_db)
):
    """
    Get list of articles with filtering and pagination.
    Public endpoint - no authentication required.
    """
    offset = (page - 1) * page_size
    is_featured = featured if featured is not None else None
    
    articles, total = await article_service.get_articles(
        db,
        category=category,
        is_featured=is_featured,
        source=source,
        limit=page_size,
        offset=offset
    )

    return ArticleListSchema(
        articles=[a.to_dict() for a in articles],
        total=total,
        page=page,
        page_size=page_size
    )


@router.get("/featured", response_model=ArticleListSchema)
async def get_featured_articles(
    limit: int = Query(5, ge=1, le=20, description="Number of articles"),
    db: AsyncSession = Depends(get_db)
):
    """Get featured articles (recommended content)."""
    articles = await article_service.get_featured_articles(db, limit=limit)
    
    return ArticleListSchema(
        articles=[a.to_dict() for a in articles],
        total=len(articles),
        page=1,
        page_size=limit
    )


@router.get("/categories")
async def get_article_categories(
    db: AsyncSession = Depends(get_db)
):
    """Get list of available article categories."""
    categories = await article_service.get_categories(db)
    return {
        "categories": categories,
        "total": len(categories)
    }


@router.get("/search", response_model=ArticleListSchema)
async def search_articles(
    q: str = Query(..., min_length=2, description="Search query"),
    limit: int = Query(20, ge=1, le=100, description="Results limit"),
    db: AsyncSession = Depends(get_db)
):
    """Search articles by title or content."""
    articles = await article_service.search_articles(db, search_query=q, limit=limit)
    
    return ArticleListSchema(
        articles=[a.to_dict() for a in articles],
        total=len(articles),
        page=1,
        page_size=limit
    )


@router.get("/{article_id}", response_model=ArticleResponseSchema)
async def get_article(
    article_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user_optional)
):
    """
    Get specific article by ID.
    Optionally increments view count if user is authenticated.
    """
    article = await article_service.get_article_by_id(db, article_id)
    if not article:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Article not found"
        )
    
    # Increment view count if user is authenticated
    if current_user:
        article = await article_service.increment_view_count(db, article_id)
    
    return article


@router.post("/{article_id}/view", response_model=ArticleViewSchema)
async def mark_article_viewed(
    article_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    Mark article as viewed (increments view count).
    Can be called without authentication.
    """
    try:
        await article_service.increment_view_count(db, article_id)
        return ArticleViewSchema(viewed=True)
    except Exception:
        # If article doesn't exist, still return success for privacy
        return ArticleViewSchema(viewed=True)


# Admin endpoints (require authentication)

@router.post("/", response_model=ArticleResponseSchema)
async def create_article(
    article_data: ArticleCreateSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Create a new article.
    Admin endpoint - requires authentication.
    """
    # TODO: Add admin check
    # if not current_user.is_admin:
    #     raise HTTPException(status_code=403, detail="Admin access required")
    
    article = await article_service.create_article(
        db,
        title=article_data.title,
        content=article_data.content,
        summary=article_data.summary,
        source=article_data.source,
        source_url=article_data.source_url,
        category=article_data.category,
        tags=article_data.tags,
        is_featured=article_data.is_featured,
        seo_title=article_data.seo_title,
        seo_description=article_data.seo_description,
        seo_keywords=article_data.seo_keywords
    )
    return article


@router.put("/{article_id}", response_model=ArticleResponseSchema)
async def update_article(
    article_id: str,
    article_data: ArticleUpdateSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Update existing article.
    Admin endpoint - requires authentication.
    """
    # TODO: Add admin check
    
    # Prepare update data
    update_data = {}
    for field, value in article_data.model_dump(exclude_unset=True).items():
        update_data[field] = value
    
    article = await article_service.update_article(db, article_id, **update_data)
    return article


@router.delete("/{article_id}")
async def delete_article(
    article_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Delete an article.
    Admin endpoint - requires authentication.
    """
    # TODO: Add admin check
    
    await article_service.delete_article(db, article_id)
    return {"message": "Article deleted successfully"}
