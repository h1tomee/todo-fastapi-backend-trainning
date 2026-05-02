from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

# Твои новые импорты из соседних папок
from app.db.database import get_db
from app.models.category import CategoryORM
from app.schemas.category import Categories, CategoriesName

# Создаем роутер. Теперь все пути будут начинаться с /categories
router = APIRouter(prefix="/categories", tags=["Categories3"])

@router.get("/", response_model=list[Categories])
async def get_categories_db(db: Session = Depends(get_db)):
    # Используем scalars().all() для получения списка объектов
    categories_from_db = db.scalars(select(CategoryORM)).all()
    return categories_from_db

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=Categories)
async def add_categories(payload: CategoriesName, db: Session = Depends(get_db)):
    new_category = CategoryORM(name=payload.name)
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

@router.patch("/{category_id}", response_model=Categories)
async def edit_category(category_id: str, payload: CategoriesName, db: Session = Depends(get_db)):
    category_to_update = db.get(CategoryORM, category_id)
    if category_to_update and payload.name:
        category_to_update.name = payload.name
        db.commit()
        db.refresh(category_to_update)
    return category_to_update

@router.delete("/{category_id}")
async def delete_category(category_id: str, db: Session = Depends(get_db)):
    category_for_delete = db.get(CategoryORM, category_id)
    if category_for_delete:
        db.delete(category_for_delete)
        db.commit()
    return {"status": "deleted"}

