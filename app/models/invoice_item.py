from sqlalchemy import (
    String,
    Integer,
    Numeric,
    ForeignKey,
    CheckConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base


class InvoiceItem(Base):
    __tablename__ = "invoice_items"

    __table_args__ = (
    CheckConstraint(
        "quantity > 0",
        name="ck_invoice_items_quantity_positive",
    ),
    CheckConstraint(
        "unit_price >= 0",
        name="ck_invoice_items_unit_price_nonnegative",
    ),
    CheckConstraint(
        "line_total >= 0",
        name="ck_invoice_items_line_total_nonnegative",
    ),
)

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    invoice_id: Mapped[int] = mapped_column(
        ForeignKey("invoices.id"),
        nullable=False,
        index=True,
    )

    description: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )

    quantity: Mapped[float] = mapped_column(
        Numeric(12, 3),
        nullable=False,
    )

    unit_price: Mapped[float] = mapped_column(
        Numeric(14, 2),
        nullable=False,
    )

    line_total: Mapped[float] = mapped_column(
        Numeric(14, 2),
        nullable=False,
    )

    invoice = relationship(
    "Invoice",
    back_populates="items",
    )
