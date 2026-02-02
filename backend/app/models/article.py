"""Article model for motivational/educational content."""
from sqlalchemy import Column, String, Text, Boolean, Integer, JSON, Index
from app.models.base import BaseModel
from typing import Dict, Any


class Article(BaseModel):
    """
    Model for motivational/educational articles.
    Stores articles about alcohol harm and healthy lifestyle.
    """
    __tablename__ = "articles"

    # Main information
    title = Column(String(500), nullable=False)
    content = Column(Text, nullable=False)
    summary = Column(Text, nullable=True)  # Short description for preview

    # Source and categorization
    source = Column(String(200), nullable=False, index=True)  # WHO, Минздрав, etc.
    source_url = Column(String(1000), nullable=True)  # Link to original
    category = Column(String(100), default="general", index=True)  # health, psychology, nutrition, etc.
    tags = Column(JSON, default=list, nullable=False)  # ["алкоголь", "здоровье", "цирроз"]

    # Status
    is_active = Column(Boolean, default=True, nullable=False, index=True)
    is_featured = Column(Boolean, default=False, nullable=False)  # Recommended article

    # Metrics
    view_count = Column(Integer, default=0, nullable=False)
    share_count = Column(Integer, default=0, nullable=False)
    like_count = Column(Integer, default=0, nullable=False)

    # SEO
    seo_title = Column(String(200), nullable=True)
    seo_description = Column(Text, nullable=True)
    seo_keywords = Column(JSON, default=list, nullable=True)

    # Indexes
    __table_args__ = (
        Index('idx_article_category_active', 'category', 'is_active'),
        Index('idx_article_featured_active', 'is_featured', 'is_active'),
        Index('idx_article_source_active', 'source', 'is_active'),
    )

    def __repr__(self):
        return f"<Article(id={self.id}, title={self.title[:50]}, category={self.category})>"

    def to_dict(self) -> Dict[str, Any]:
        """Convert article to dictionary for API responses."""
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "summary": self.summary,
            "source": self.source,
            "sourceUrl": self.source_url,
            "category": self.category,
            "tags": self.tags or [],
            "isActive": self.is_active,
            "isFeatured": self.is_featured,
            "viewCount": self.view_count,
            "shareCount": self.share_count,
            "likeCount": self.like_count,
            "seoTitle": self.seo_title,
            "seoDescription": self.seo_description,
            "seoKeywords": self.seo_keywords or [],
            "createdAt": self.created_at.isoformat() if self.created_at else None,
            "updatedAt": self.updated_at.isoformat() if self.updated_at else None,
        }

    def increment_view_count(self) -> None:
        """Increment view counter."""
        self.view_count += 1
