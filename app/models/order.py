from __future__ import annotations
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Float, String, DateTime, ForeignKey, Integer
from .base import Base
from typing import TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from .order_details import OrderDetails


class Order(Base):
    __tablename__ = "orders"
    id: Mapped[int] = mapped_column(primary_key=True)
    # If you keep customer records, this can reference them; otherwise nullable.
    customer_id: Mapped[int | None] = mapped_column(index=True, nullable=True)
    # Snapshot fields from Stripe
    customer_name: Mapped[str | None] = mapped_column(String, nullable=True)
    customer_email: Mapped[str | None] = mapped_column(String, nullable=True, index=True)
    stripe_session_id: Mapped[str | None] = mapped_column(String, unique=True, index=True)
    amount: Mapped[float]
    currency: Mapped[str | None] = mapped_column(String, nullable=True)
    shipping_address: Mapped[str | None] = mapped_column(String, nullable=True)
    order_date: Mapped[datetime] = mapped_column(default=datetime.utcnow, index=True)
    # Default to 'unfulfilled' per user's preference
    order_status: Mapped[str] = mapped_column(default="unfulfilled", index=True)

    details: Mapped[list["OrderDetails"]] = relationship(back_populates="order")
