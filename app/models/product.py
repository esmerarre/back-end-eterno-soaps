from __future__ import annotations
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import JSON, String, Text
from .category import Category
from .product_categories import association_table
from .base import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .category import Category
    from .product_variant import ProductVariant

class Product(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(index=True)
    description: Mapped[str]
    long_description: Mapped[str | None] = mapped_column(Text, nullable=True)
    ingredients: Mapped[list] = mapped_column(JSON)
    img_key: Mapped[str | None] = mapped_column(String, nullable=True)

    # Relationships
    categories: Mapped[list["Category"]] = relationship(secondary=association_table, back_populates="products")
    variants: Mapped[list["ProductVariant"]] = relationship(back_populates="product", cascade="all, delete-orphan", passive_deletes=True)
