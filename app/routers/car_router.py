from fastapi import APIRouter
from schemas.car_schema import Car
from services.car_service import *

router = APIRouter(prefix="/cars", tags=["cars"])

@router.get("/")
def list_cars():
    return get_all_cars_service()

@router.post("/")
def create_car(car: Car):
    return create_car_service(car)

@router.get("/{car_id}")
def get_car(car_id: str):
    return get_car_by_id_service(car_id)

@router.put("/{car_id}")
def update_car(car_id: str, car: Car):
    return update_car_service(car_id, car)

@router.delete("/{car_id}")
def delete_car(car_id: str):
    return delete_car_service(car_id)
