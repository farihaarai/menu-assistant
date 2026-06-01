from app.database import SessionLocal, engine
from app import models, crud

# Create all tables
models.Base.metadata.create_all(bind=engine)

def seed():
    db = SessionLocal()

    try:
        print("Seeding database...")

        # ─── Categories ──────────────────────────────────────────
        categories = [
            "Main Course", "Pizza", "Seafood", "Salad",
            "Bowl", "Mexican", "Dessert", "Breakfast", "Soup"
        ]
        category_map = {}
        for name in categories:
            existing = crud.get_category_by_name(db, name)
            if not existing:
                cat = crud.create_category(db, name)
                category_map[name] = cat.id
                print(f"  Created category: {name}")
            else:
                category_map[name] = existing.id
                print(f"  Category already exists: {name}")

        # ─── Allergens ───────────────────────────────────────────
        allergens = [
            "dairy", "gluten", "nuts", "eggs",
            "soy", "fish", "shellfish", "sesame"
        ]
        allergen_map = {}
        for name in allergens:
            existing = crud.get_allergen_by_name(db, name)
            if not existing:
                a = crud.create_allergen(db, name)
                allergen_map[name] = a.id
                print(f"  Created allergen: {name}")
            else:
                allergen_map[name] = existing.id
                print(f"  Allergen already exists: {name}")

        # ─── Dietary Tags ─────────────────────────────────────────
        dietary_tags = [
            "vegetarian", "vegan", "gluten-free", "dairy-free", "nut-free"
        ]
        tag_map = {}
        for name in dietary_tags:
            existing = crud.get_dietary_tag_by_name(db, name)
            if not existing:
                t = crud.create_dietary_tag(db, name)
                tag_map[name] = t.id
                print(f"  Created dietary tag: {name}")
            else:
                tag_map[name] = existing.id
                print(f"  Dietary tag already exists: {name}")

        # ─── Menu Items ───────────────────────────────────────────
        menu_items = [
            {
                "name": "Paneer Butter Masala",
                "description": "Soft paneer cubes in a rich, creamy tomato-based gravy with aromatic spices. Served with naan or rice.",
                "price": 14.99,
                "cuisine": "Indian",
                "spicy_level": "mild",
                "category_id": category_map["Main Course"],
                "allergen_ids": [allergen_map["dairy"], allergen_map["nuts"]],
                "dietary_tag_ids": [tag_map["vegetarian"], tag_map["gluten-free"]]
            },
            {
                "name": "Margherita Pizza",
                "description": "Classic Neapolitan pizza with hand-stretched dough, San Marzano tomato sauce, fresh mozzarella and basil.",
                "price": 13.99,
                "cuisine": "Italian",
                "spicy_level": "not spicy",
                "category_id": category_map["Pizza"],
                "allergen_ids": [allergen_map["gluten"], allergen_map["dairy"]],
                "dietary_tag_ids": [tag_map["vegetarian"]]
            },
            {
                "name": "Grilled Salmon",
                "description": "Atlantic salmon fillet grilled to perfection, served with lemon butter sauce and seasonal vegetables.",
                "price": 22.99,
                "cuisine": "Continental",
                "spicy_level": "not spicy",
                "category_id": category_map["Seafood"],
                "allergen_ids": [allergen_map["fish"], allergen_map["dairy"]],
                "dietary_tag_ids": [tag_map["gluten-free"]]
            },
            {
                "name": "Spicy Thai Basil Chicken",
                "description": "Stir-fried minced chicken with fresh Thai basil, chilies, fish sauce and oyster sauce. Served with jasmine rice.",
                "price": 16.99,
                "cuisine": "Thai",
                "spicy_level": "very spicy",
                "category_id": category_map["Main Course"],
                "allergen_ids": [allergen_map["soy"], allergen_map["fish"], allergen_map["eggs"]],
                "dietary_tag_ids": []
            },
            {
                "name": "Caesar Salad",
                "description": "Crisp romaine lettuce tossed with house-made Caesar dressing, parmesan shavings and crunchy croutons.",
                "price": 11.99,
                "cuisine": "American",
                "spicy_level": "not spicy",
                "category_id": category_map["Salad"],
                "allergen_ids": [allergen_map["gluten"], allergen_map["dairy"], allergen_map["fish"], allergen_map["eggs"]],
                "dietary_tag_ids": []
            },
            {
                "name": "Vegan Buddha Bowl",
                "description": "Nourishing bowl with roasted chickpeas, quinoa, avocado, roasted sweet potato, kale and tahini dressing.",
                "price": 15.99,
                "cuisine": "Fusion",
                "spicy_level": "not spicy",
                "category_id": category_map["Bowl"],
                "allergen_ids": [allergen_map["sesame"]],
                "dietary_tag_ids": [tag_map["vegan"], tag_map["vegetarian"], tag_map["gluten-free"]]
            },
            {
                "name": "Beef Tacos",
                "description": "Three corn tortillas filled with seasoned ground beef, pico de gallo, shredded cheese, sour cream and guacamole.",
                "price": 13.99,
                "cuisine": "Mexican",
                "spicy_level": "medium",
                "category_id": category_map["Mexican"],
                "allergen_ids": [allergen_map["dairy"]],
                "dietary_tag_ids": [tag_map["gluten-free"]]
            },
            {
                "name": "Chocolate Lava Cake",
                "description": "Warm dark chocolate cake with a molten center, served with vanilla ice cream and raspberry coulis.",
                "price": 8.99,
                "cuisine": "French",
                "spicy_level": "not spicy",
                "category_id": category_map["Dessert"],
                "allergen_ids": [allergen_map["gluten"], allergen_map["dairy"], allergen_map["eggs"]],
                "dietary_tag_ids": [tag_map["vegetarian"]]
            },
            {
                "name": "Avocado Toast",
                "description": "Sourdough toast topped with smashed avocado, cherry tomatoes, feta cheese, and a poached egg.",
                "price": 10.99,
                "cuisine": "American",
                "spicy_level": "not spicy",
                "category_id": category_map["Breakfast"],
                "allergen_ids": [allergen_map["gluten"], allergen_map["dairy"], allergen_map["eggs"]],
                "dietary_tag_ids": [tag_map["vegetarian"]]
            },
            {
                "name": "Tomato Basil Soup",
                "description": "Creamy roasted tomato soup with fresh basil, served with a side of crusty bread.",
                "price": 8.99,
                "cuisine": "Italian",
                "spicy_level": "not spicy",
                "category_id": category_map["Soup"],
                "allergen_ids": [allergen_map["dairy"], allergen_map["gluten"]],
                "dietary_tag_ids": [tag_map["vegetarian"]]
            }
        ]

        for item_data in menu_items:
            existing = crud.get_menu_item_by_name(db, item_data["name"])
            if not existing:
                crud.create_menu_item(db, item_data.copy())
                print(f"  Created menu item: {item_data['name']}")
            else:
                print(f"  Menu item already exists: {item_data['name']}")

        print("\nDatabase seeded successfully!")
        print(f"  {len(categories)} categories")
        print(f"  {len(allergens)} allergens")
        print(f"  {len(dietary_tags)} dietary tags")
        print(f"  {len(menu_items)} menu items")

    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed()