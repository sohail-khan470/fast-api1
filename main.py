from fastapi import FastAPI, Depends
import models
from db.db import engine, get_db, SessionLocal
from typing import Annotated
from sqlalchemy.orm import Session
from models import Todo
from starlette import status


db = get_db()

app = FastAPI()


@app.get("/", status_code=status.HTTP_200_OK)
def get_all(db: Annotated[Session, Depends(get_db)]):
    todos = db.query(Todo).all()
    return todos


@app.get("/{id}", status_code=status.HTTP_200_OK)
def get_one(db: Annotated[Session, Depends(get_db)], id: int):
    todo = db.query(Todo).get(id)
    return todo


models.Base.metadata.create_all(bind=engine)
