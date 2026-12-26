
from sqlalchemy import String, Integer, DateTime, func, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import relationship

from app.database.base import Base


class Document(Base):
    __tablename__ = "documents"

    __table_args__ = (
    CheckConstraint(
        "file_size >= 0",
        name="ck_documents_file_size_nonnegative",
    ),
)

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    file_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    file_size: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    file_path: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )

    uploaded_by: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="uploaded",
    )

    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    invoices = relationship(
    "Invoice",
    back_populates="document",
    uselist=False,
    cascade="all, delete-orphan",
    )


    chunks = relationship(
    "DocumentChunk",
    back_populates="document",
    cascade="all, delete-orphan",
    )

    automation_logs = relationship(
    "AutomationLog",
    back_populates="document",
    cascade="all, delete-orphan",
    )

    ai_interactions = relationship(
    "AIInteraction",
    back_populates="document",
    cascade="all, delete-orphan",
    )