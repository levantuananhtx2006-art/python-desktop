from dataclasses import dataclass
from typing import Optional


@dataclass
class User:
    id: Optional[int]
    email: str
    password: str
    role: str


@dataclass
class Category:
    id: Optional[int]
    name: str
    thumbnail: Optional[str] = None


@dataclass
class Product:
    id: Optional[int]
    name: str
    price: float
    quantity: int
    view: int = 0
    description: Optional[str] = None
    category_id: Optional[int] = None
    created_at: Optional[str] = None


@dataclass
class Order:
    id: Optional[int]
    code: str
    user_id: Optional[int]
    status: str
    created_at: Optional[str] = None


@dataclass
class OrderItem:
    id: Optional[int]
    order_id: Optional[int]
    product_id: Optional[int]
    quantity: int
    price: float