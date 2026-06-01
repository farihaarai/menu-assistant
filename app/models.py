from sqlalchemy import Column, Integer, String, Float, Boolean, Table, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

# Many-to-many: menu items <-> allergens
item_allergens = Table(
    "item_allergens",
    Base.metadata,
    Column("item_id", Integer, ForeignKey("menu_items.id")),
    Column("allergen_id", Integer, ForeignKey("allergens.id"))
)

# Many-to-many: menu items <-> dietary tags
item_dietary_tags = Table(
    "item_dietary_tags",
    Base.metadata,
    Column("item_id", Integer, ForeignKey("menu_items.id")),
    Column("tag_id", Integer, ForeignKey("dietary_tags.id"))
)


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)

    # One category has many menu items
    items = relationship("MenuItem", back_populates="category")


class Allergen(Base):
    __tablename__ = "allergens"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)


class DietaryTag(Base):
    __tablename__ = "dietary_tags"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)


class MenuItem(Base):
    __tablename__ = "menu_items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String)
    price = Column(Float, nullable=False)
    cuisine = Column(String)
    spicy_level = Column(String, default="not spicy")  # not spicy / mild / medium / very spicy
    is_available = Column(Boolean, default=True)

    # Foreign key to category
    category_id = Column(Integer, ForeignKey("categories.id"))
    category = relationship("Category", back_populates="items")

    # Many-to-many relationships
    allergens = relationship("Allergen", secondary=item_allergens)
    dietary_tags = relationship("DietaryTag", secondary=item_dietary_tags)