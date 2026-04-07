from fastapi import FastAPI
from routers.user_router import router as user_router
from routers.car_router import router as car_router

app = FastAPI()

app.include_router(user_router)
app.include_router(car_router)

@app.get("/")
def home():
    return {"Message": "FastAPI + MongoDB + Docker"}