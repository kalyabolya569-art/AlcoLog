"""Seed articles for AlcoLog application."""
import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.database import engine


async def seed_articles():
    """Seed articles into the database."""
    
    articles = [
        {
            "title": "Alcohol use and burden for 195 countries and territories, 1990-2016: a systematic analysis for the Global Burden of Disease Study 2016",
            "summary": "Крупнейшее исследование влияния алкоголя на здоровье, охватывающее 195 стран за 27 лет. Исследование показывает, что никакого безопасного уровня потребления алкоголя не существует.",
            "content": """
# Глобальное исследование вреда алкоголя

## Основные выводы:

Исследование, опубликованное в авторитетном медицинском журнале The Lancet, провело анализ данных из 195 стран за период 1990-2016 годов. В исследовании были изучены данные от 28 миллионов человек по всему миру.

### Ключевые результаты:

1. **Алкоголь является ведущим фактором риска** для преждевременной смерти и инвалидности среди людей в возрасте от 15 до 49 лет.

2. **Не существует безопасного уровня потребления алкоголя**. Даже умеренное употребление (1-2 напитка в день) связано с повышенным риском развития различных заболеваний.

3. **В 2016 году алкоголь стал причиной**:
   - 2.8 миллиона смертей globally
   - 1.6% всех смертей среди женщин
   - 6.8% всех смертей среди мужчин

4. **Для людей в возрасте 15-49 лет**:
   - Алкоголь является причиной 12.2% всех смертей у мужчин
   - 3.8% всех смертей у женщин

### Заболевания, связанные с употреблением алкоголя:

- Цирроз печени
- Рак (ротовой полости, пищевода, печени, молочной железы, кишечника)
- Сердечно-сосудистые заболевания
- Травмы и несчастные случаи
- Психические расстройства

### Рекомендации:

Исследователи рекомендуют пересмотреть политику в отношении алкоголя и усилить меры по снижению его потребления на уровне населения.

## Источник:
The Lancet, "Alcohol use and burden for 195 countries and territories, 1990-2016: a systematic analysis for the Global Burden of Disease Study 2016"

DOI: https://doi.org/10.1016/S0140-6736(18)31310-2
            """,
            "source": "The Lancet",
            "source_url": "https://www.thelancet.com/article/S0140-6736(18)31310-2/fulltext",
            "category": "health",
            "tags": ["алкоголь", "здоровье", "исследование", "The Lancet", "вред", "риски"],
            "is_featured": True,
            "seo_title": "Исследование The Lancet: Влияние алкоголя на здоровье - Глобальное исследование 195 стран",
            "seo_description": "Крупнейшее исследование влияния алкоголя на здоровье. Результаты анализа 195 стран за 27 лет показывают, что безопасного уровня алкоголя не существует.",
            "seo_keywords": ["алкоголь", "здоровье", "The Lancet", "исследование", "вред алкоголя", "болезни", "цирроз", "рак"]
        }
    ]
    
    print("Seeding articles...")
    
    from sqlalchemy.ext.asyncio import AsyncSession
    async with engine.begin() as conn:
        for article_data in articles:
            try:
                # Check if article already exists
                from sqlalchemy import text
                result = await conn.execute(
                    text("SELECT id FROM articles WHERE source_url = :url"),
                    {"url": article_data["source_url"]}
                )
                existing = result.fetchone()
                
                if existing:
                    print(f"✓ Article already exists: {article_data['title'][:50]}...")
                    continue
                
                # Create new article
                import uuid
                from datetime import datetime
                import json
                
                await conn.execute(
                    text("""
                        INSERT INTO articles (
                            id, title, content, summary, source, source_url,
                            category, tags, is_active, is_featured, view_count,
                            share_count, like_count, seo_title, seo_description,
                            seo_keywords, created_at, updated_at
                        ) VALUES (
                            :id, :title, :content, :summary, :source, :source_url,
                            :category, :tags, :is_active, :is_featured, :view_count,
                            :share_count, :like_count, :seo_title, :seo_description,
                            :seo_keywords, :created_at, :updated_at
                        )
                    """),
                    {
                        "id": str(uuid.uuid4()),
                        "title": article_data["title"],
                        "content": article_data["content"],
                        "summary": article_data["summary"],
                        "source": article_data["source"],
                        "source_url": article_data["source_url"],
                        "category": article_data["category"],
                        "tags": json.dumps(article_data["tags"]),
                        "is_active": True,
                        "is_featured": article_data["is_featured"],
                        "view_count": 0,
                        "share_count": 0,
                        "like_count": 0,
                        "seo_title": article_data.get("seo_title"),
                        "seo_description": article_data.get("seo_description"),
                        "seo_keywords": json.dumps(article_data.get("seo_keywords", [])),
                        "created_at": datetime.now(),
                        "updated_at": datetime.now(),
                    }
                )
                print(f"✓ Created article: {article_data['title'][:50]}...")
                
            except Exception as e:
                print(f"✗ Error creating article: {e}")
    
    print("\nSeeding completed!")


if __name__ == "__main__":
    asyncio.run(seed_articles())
