"""Article schemas for validation and serialization."""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class ArticleBaseSchema(BaseModel):
    """Base article schema."""
    title: str = Field(..., min_length=1, max_length=500)
    content: str = Field(..., min_length=1)
    summary: Optional[str] = Field(None, max_length=500)
    source: str = Field(..., min_length=1, max_length=200)
    source_url: Optional[str] = Field(None, max_length=1000)
    category: str = "general"
    tags: List[str] = Field(default_factory=list)
    is_featured: bool = False


class ArticleCreateSchema(ArticleBaseSchema):
    """Schema for creating article (admin only)."""
    seo_title: Optional[str] = Field(None, max_length=200)
    seo_description: Optional[str] = Field(None, max_length=500)
    seo_keywords: Optional[List[str]] = Field(default_factory=list)


class ArticleUpdateSchema(BaseModel):
    """Schema for updating article (admin only)."""
    title: Optional[str] = Field(None, min_length=1, max_length=500)
    content: Optional[str] = Field(None, min_length=1)
    summary: Optional[str] = Field(None, max_length=500)
    source: Optional[str] = Field(None, min_length=1, max_length=200)
    source_url: Optional[str] = Field(None, max_length=1000)
    category: Optional[str] = None
    tags: Optional[List[str]] = None
    is_active: Optional[bool] = None
    is_featured: Optional[bool] = None


class ArticleResponseSchema(BaseModel):
    """Schema for article response."""
    id: str
    title: str
    content: str
    summary: Optional[str] = None
    source: str
    source_url: Optional[str] = None
    category: str
    tags: List[str]
    is_active: bool
    is_featured: bool
    view_count: int
    share_count: int
    like_count: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class ArticleListSchema(BaseModel):
    """Schema for list of articles."""
    articles: List[ArticleResponseSchema]
    total: int
    page: int
    page_size: int


class ArticleViewSchema(BaseModel):
    """Schema for marking article as viewed."""
    viewed: bool = True
