from fastapi import FastAPI

from database.database import engine

from models.product_model import ProductDB

from routers.product_router import router

ProductDB.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)


@app.get("/")
def greet():

    return {
        "message": "Welcome to Aryan's Product API"
    }