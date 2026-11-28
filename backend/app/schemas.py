from pydantic import BaseModel, Field
from typing import Optional

class LoginRequest(BaseModel):
    username: str
    password: str

class ProductCreate(BaseModel):
    sku: str
    name: str
    category: str
    description: str = ""
    cost_price: float = Field(gt=0)
    current_price: float = Field(gt=0)
    min_price: float = Field(gt=0)
    max_price: float = Field(gt=0)
    stock: int = Field(ge=0)
    reorder_threshold: int = Field(default=10, ge=0)
    competitor_price: float = Field(default=0, ge=0)
    season: str = "all"

class OrderLine(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)

class OrderCreate(BaseModel):
    items: list[OrderLine]

class CompetitorUpdate(BaseModel):
    product_id: int
    competitor: str = "Competitor"
    price: float = Field(gt=0)

class RecommendRequest(BaseModel):
    product_id: int
    objective: str = "profit"
    max_change_pct: float = Field(default=15, gt=0, le=50)

class PriceDecision(BaseModel):
    recommendation_id: int
    decision: str
