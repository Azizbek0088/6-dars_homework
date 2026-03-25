from typing import List
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base
from sqlalchemy import String, ForeignKey, TEXT

class Category(Base):
    __tablename__ = 'categories'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(250))

    news: Mapped[List["News"]] = relationship(back_populates='category')

class News(Base):
    __tablename__ = 'news'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(250), nullable=False)
    content:Mapped[str] = mapped_column(TEXT, nullable=False)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    category: Mapped["Category"] = relationship(back_populates='news')