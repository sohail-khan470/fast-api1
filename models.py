from db.db import Base
from sqlalchemy import Column, Integer, String, Boolean


class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, autoincrement=True)  # int + auto increment
    title = Column(String, nullable=False)  # title as string
    description = Column(String, nullable=True)  # description as string
    priority = Column(Integer, nullable=True)  # priority as int
    complete = Column(Boolean, default=False, nullable=False)  # complete, default False
