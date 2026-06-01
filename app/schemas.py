from pydantic import BaseModel
from typing import List, Optional


# ─── Category Schemas ───────────────────────────────────────────

class CategoryBase(BaseModel):
    name: str

class CategoryCreate(CategoryBase):
    pass

class CategoryResponse(CategoryBase):
    id: int

    class Config:
        from_attributes = True


# ─── Allergen Schemas ────────────────────────────────────────────

class AllergenBase(BaseModel):
    name: str

class AllergenCreate(AllergenBase):
    pass

class AllergenResponse(AllergenBase):
    id: int

    class Config:
        from_attributes = True


# ─── Dietary Tag Schemas ─────────────────────────────────────────

class DietaryTagBase(BaseModel):
    name: str

class DietaryTagCreate(DietaryTagBase):
    pass

class DietaryTagResponse(DietaryTagBase):
    id: int

    class Config:
        from_attributes = True


# ─── Menu Item Schemas ───────────────────────────────────────────

class MenuItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    cuisine: Optional[str] = None
    spicy_level: Optional[str] = "not spicy"
    is_available: Optional[bool] = True
    category_id: int
    allergen_ids: Optional[List[int]] = []
    dietary_tag_ids: Optional[List[int]] = []

class MenuItemResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float
    cuisine: Optional[str]
    spicy_level: Optional[str]
    is_available: bool
    category: Optional[CategoryResponse]
    allergens: List[AllergenResponse] = []
    dietary_tags: List[DietaryTagResponse] = []

    class Config:
        from_attributes = True


# ─── Chat Schemas ────────────────────────────────────────────────

class ChatRequest(BaseModel):
    message: str
    conversation_history: Optional[List[dict]] = []

class ChatResponse(BaseModel):
    reply: str