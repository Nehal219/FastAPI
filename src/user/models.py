from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String
from src.utils.db import Base


class UserModel(Base):
    __tablename__ = 'user_table'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    username: Mapped[str] = mapped_column(String, nullable=False)
    hash_password: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String)
    mobile: Mapped[str] = mapped_column(String)