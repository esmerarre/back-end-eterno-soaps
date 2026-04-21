from __future__ import annotations
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String
from .base import Base
from typing import TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from .order import Order
    from .product_variant import ProductVariant


class OrderDetails(Base):
    __tablename__ = "order_details"
    id: Mapped[int] = mapped_column(primary_key=True)
    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id"), index=True)
    # Optional link to a product variant if you can match it
    product_variant_id: Mapped[int | None] = mapped_column(ForeignKey("product_variants.id"), index=True, nullable=True)
    # Snapshot of product data at purchase time
    product_name: Mapped[str | None] = mapped_column(String, nullable=True)
    stripe_price_id: Mapped[str | None] = mapped_column(String, nullable=True)
    price: Mapped[float]
    quantity: Mapped[int]
    total_price: Mapped[float | None] = mapped_column(nullable=True)
    date: Mapped[datetime] = mapped_column(default=datetime.utcnow)

    order: Mapped["Order"] = relationship(back_populates="details")
    product_variant: Mapped["ProductVariant"] = relationship()
