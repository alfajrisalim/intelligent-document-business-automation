from sqlalchemy import (
    String,
    Integer,
    Date,
    DateTime,
    Numeric,
    ForeignKey,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Invoice(Base):
    __tablename__ = "invoices"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    document_id: Mapped[int] = mapped_column(
        ForeignKey("documents.id"),
        unique=True,
        nullable=False,
    )

    customer_id: Mapped[int | None] = mapped_column(
        ForeignKey("customers.id"),
        nullable=True,
    )

    invoice_number: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    invoice_date: Mapped[Date | None] = mapped_column(
        Date,
        nullable=True,
    )

    due_date: Mapped[Date | None] = mapped_column(
        Date,
        nullable=True,
    )

    subtotal: Mapped[float | None] = mapped_column(
        Numeric(14, 2),
        nullable=True,
    )

    tax: Mapped[float | None] = mapped_column(
        Numeric(14, 2),
        nullable=True,
    )

    total: Mapped[float | None] = mapped_column(
        Numeric(14, 2),
        nullable=True,
    )

    currency: Mapped[str | None] = mapped_column(
        String(3),
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="extracted",
    )

    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    document = relationship(
    "Document",
    back_populates="invoices",
    )

    customer = relationship(
    "Customer",
    back_populates="invoices",
    )

    items = relationship(
    "InvoiceItem",
    back_populates="invoice",
    cascade="all, delete-orphan",
    )