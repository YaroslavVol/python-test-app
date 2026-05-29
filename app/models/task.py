from datetime import datetime

from sqlalchemy import String, DateTime, func
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.core.database import Base
from app.enums.status import Status

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(30))
    description: Mapped[str] = mapped_column(String(250))
    status: Mapped[Status] = mapped_column(default=Status.NEW)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=func.now, onupdate=func.now, nullable=False)

