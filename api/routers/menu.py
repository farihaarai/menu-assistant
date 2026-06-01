from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import crud, schemas

router = APIRouter()


# ─── Categories ──────────────────────────────────────────────────

@router.get("/categories", response_model=list[schemas.CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    return crud.get_all_categories(db)


@router.post("/categories", response_model=schemas.CategoryResponse)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    existing = crud.get_category_by_name(db, category.name)
    if existing:
        raise HTTPException(status_code=400, detail="Category already exists")
    return crud.create_category(db, category.name)


# ─── Allergens ───────────────────────────────────────────────────

@router.get("/allergens", response_model=list[schemas.AllergenResponse])
def get_allergens(db: Session = Depends(get_db)):
    return crud.get_all_allergens(db)


@router.post("/allergens", response_model=schemas.AllergenResponse)
def create_allergen(allergen: schemas.AllergenCreate, db: Session = Depends(get_db)):
    existing = crud.get_allergen_by_name(db, allergen.name)
    if existing:
        raise HTTPException(status_code=400, detail="Allergen already exists")
    return crud.create_allergen(db, allergen.name)


# ─── Dietary Tags ─────────────────────────────────────────────────

@router.get("/dietary-tags", response_model=list[schemas.DietaryTagResponse])
def get_dietary_tags(db: Session = Depends(get_db)):
    return crud.get_all_dietary_tags(db)


@router.post("/dietary-tags", response_model=schemas.DietaryTagResponse)
def create_dietary_tag(tag: schemas.DietaryTagCreate, db: Session = Depends(get_db)):
    existing = crud.get_dietary_tag_by_name(db, tag.name)
    if existing:
        raise HTTPException(status_code=400, detail="Dietary tag already exists")
    return crud.create_dietary_tag(db, tag.name)


# ─── Menu Items ───────────────────────────────────────────────────

@router.get("/items", response_model=list[schemas.MenuItemResponse])
def get_menu_items(db: Session = Depends(get_db)):
    return crud.get_all_menu_items(db)


@router.get("/items/{item_id}", response_model=schemas.MenuItemResponse)
def get_menu_item(item_id: int, db: Session = Depends(get_db)):
    item = crud.get_menu_item_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return item


@router.post("/items", response_model=schemas.MenuItemResponse)
def create_menu_item(item: schemas.MenuItemCreate, db: Session = Depends(get_db)):
    item_data = item.model_dump()
    return crud.create_menu_item(db, item_data)


@router.delete("/items/{item_id}")
def delete_menu_item(item_id: int, db: Session = Depends(get_db)):
    success = crud.delete_menu_item(db, item_id)
    if not success:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return {"message": "Menu item deleted successfully"}


@router.patch("/items/{item_id}/availability")
def update_availability(item_id: int, is_available: bool, db: Session = Depends(get_db)):
    item = crud.update_menu_item_availability(db, item_id, is_available)
    if not item:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return {"message": f"Item availability updated to {is_available}"}