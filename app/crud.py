from sqlalchemy.orm import Session
from app.models import MenuItem, Category, Allergen, DietaryTag


# ─── Category Operations ─────────────────────────────────────────

def get_all_categories(db: Session):
    return db.query(Category).all()

def create_category(db: Session, name: str):
    category = Category(name=name)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

def get_category_by_name(db: Session, name: str):
    return db.query(Category).filter(Category.name == name).first()


# ─── Allergen Operations ─────────────────────────────────────────

def get_all_allergens(db: Session):
    return db.query(Allergen).all()

def create_allergen(db: Session, name: str):
    allergen = Allergen(name=name)
    db.add(allergen)
    db.commit()
    db.refresh(allergen)
    return allergen

def get_allergen_by_name(db: Session, name: str):
    return db.query(Allergen).filter(Allergen.name == name).first()


# ─── Dietary Tag Operations ──────────────────────────────────────

def get_all_dietary_tags(db: Session):
    return db.query(DietaryTag).all()

def create_dietary_tag(db: Session, name: str):
    tag = DietaryTag(name=name)
    db.add(tag)
    db.commit()
    db.refresh(tag)
    return tag

def get_dietary_tag_by_name(db: Session, name: str):
    return db.query(DietaryTag).filter(DietaryTag.name == name).first()


# ─── Menu Item Operations ────────────────────────────────────────

def get_all_menu_items(db: Session):
    return db.query(MenuItem).filter(MenuItem.is_available == True).all()

def get_menu_item_by_id(db: Session, item_id: int):
    return db.query(MenuItem).filter(MenuItem.id == item_id).first()

def get_menu_item_by_name(db: Session, name: str):
    return db.query(MenuItem).filter(MenuItem.name == name).first()

def create_menu_item(db: Session, item_data: dict):
    # Extract IDs for relationships
    allergen_ids = item_data.pop("allergen_ids", [])
    dietary_tag_ids = item_data.pop("dietary_tag_ids", [])

    # Create the menu item
    menu_item = MenuItem(**item_data)

    # Attach allergens
    if allergen_ids:
        allergens = db.query(Allergen).filter(Allergen.id.in_(allergen_ids)).all()
        menu_item.allergens = allergens

    # Attach dietary tags
    if dietary_tag_ids:
        tags = db.query(DietaryTag).filter(DietaryTag.id.in_(dietary_tag_ids)).all()
        menu_item.dietary_tags = tags

    db.add(menu_item)
    db.commit()
    db.refresh(menu_item)
    return menu_item

def delete_menu_item(db: Session, item_id: int):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if item:
        db.delete(item)
        db.commit()
        return True
    return False

def update_menu_item_availability(db: Session, item_id: int, is_available: bool):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if item:
        item.is_available = is_available
        db.commit()
        db.refresh(item)
        return item
    return None


# ─── Helper: Full Menu as Text for AI ───────────────────────────

def get_menu_as_text(db: Session) -> str:
    items = get_all_menu_items(db)
    if not items:
        return "No menu items available."

    menu_text = "RESTAURANT MENU:\n\n"
    for item in items:
        menu_text += f"Dish: {item.name}\n"
        menu_text += f"Category: {item.category.name if item.category else 'N/A'}\n"
        menu_text += f"Cuisine: {item.cuisine or 'N/A'}\n"
        menu_text += f"Price: ${item.price:.2f}\n"
        menu_text += f"Description: {item.description or 'N/A'}\n"
        menu_text += f"Spicy Level: {item.spicy_level}\n"
        menu_text += f"Allergens: {', '.join([a.name for a in item.allergens]) or 'None'}\n"
        menu_text += f"Dietary Tags: {', '.join([t.name for t in item.dietary_tags]) or 'None'}\n"
        menu_text += "-" * 40 + "\n"

    return menu_text