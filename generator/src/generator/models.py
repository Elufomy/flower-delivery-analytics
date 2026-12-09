
from datetime import date, datetime
from decimal import Decimal
from typing import Literal, Optional

from pydantic import BaseModel, Field


# Допустимые статусы курьеров
CourierStatus = Literal[
    "AVAILABLE",
    "TO_SHOP",
    "WAITING_ORDER",
    "DELIVERING",
    "OFFLINE",
]

# Допустимые статусы заказов
OrderStatus = Literal[
    "CREATED",
    "ACCEPTED",
    "COURIER_ASSIGNED",
    "COURIER_TO_SHOP",
    "PREPARING",
    "READY_FOR_PICKUP",
    "IN_DELIVERY",
    "DELIVERED",
    "CANCELLED",
    "REJECTED",
]


# 1. Покупатели
class Customer(BaseModel):
    customer_id: int
    first_name: str
    last_name: str
    email: str
    phone: str


# 2. Курьеры
class Courier(BaseModel):
    courier_id: int
    first_name: str
    last_name: str
    phone: str
    work_district: str
    vehicle: str
    status: CourierStatus
    hired_at: date


# 3. Магазины
class Shop(BaseModel):
    shop_id: int
    name: str
    city: str
    district: str
    address: str
    latitude: float
    longitude: float
    is_active: int = Field(ge=0, le=1)


# 4. Расписание магазинов
class ShopHours(BaseModel):
    shop_id: int
    day_of_week: int = Field(ge=0, le=6)
    opening_time: Optional[str] = None
    closing_time: Optional[str] = None
    is_closed: int = Field(ge=0, le=1)
    is_24_hours: int = Field(ge=0, le=1)


# 5. Товары
class Product(BaseModel):
    product_id: int
    name: str
    kind: str
    category: str
    base_price: Decimal = Field(gt=0)


# 6. Ассортимент и наличие товаров в магазинах
class ShopProduct(BaseModel):
    shop_id: int
    product_id: int
    stock_quantity: int = Field(ge=0)
    price: Decimal = Field(gt=0)
    updated_at: datetime


# 7. Заказы
class Order(BaseModel):
    order_id: int
    customer_id: int
    shop_id: int
    courier_id: Optional[int] = None

    created_at: datetime
    assigned_at: Optional[datetime] = None
    courier_arrived_at: Optional[datetime] = None
    picked_up_at: Optional[datetime] = None
    delivered_at: Optional[datetime] = None

    delivery_address: str
    delivery_latitude: float
    delivery_longitude: float
    city: str
    to_district: str

    distance_km: float = Field(gt=0)
    total_price: Decimal = Field(gt=0)
    delivery_minutes: Optional[int] = Field(default=None, ge=0)
    rating: Optional[int] = Field(default=None, ge=1, le=5)

    holiday: int = Field(ge=0, le=1)
    status: OrderStatus
    is_anomaly: int = Field(ge=0, le=1)


# 8. Товарные позиции заказа
class OrderItem(BaseModel):
    order_item_id: int
    order_id: int
    product_id: int
    quantity: int = Field(gt=0)
    unit_price: Decimal = Field(gt=0)
    line_total: Decimal = Field(gt=0)
