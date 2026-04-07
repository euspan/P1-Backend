from repositories.car_repository import *
from bson import ObjectId

def format_car(car):
    if car and "_id" in car:
        car["id"] = str(car["_id"])
        del car["_id"]
    return car

def create_car_service(car):
    result = create_car(car.model_dump())
    return {"message": "Car created", "id": str(result.inserted_id)}

def get_all_cars_service():
    cars = get_all_cars()
    return [format_car(car) for car in cars]

def get_car_by_id_service(car_id):
    try:
        car = get_car_by_id(car_id)
    except Exception:
        return {"error": "Invalid ID"}
    if not car:
        return {"error": "Car not found"}
    return format_car(car)

def update_car_service(car_id, car):
    try:
        result = update_car(car_id, car.model_dump())
    except Exception:
        return {"error": "Invalid ID"}
    if result.matched_count == 0:
        return {"error": "Car not found"}
    return {"message": "Car Updated"}

def delete_car_service(car_id):
    try:
        result = delete_car(car_id)
    except Exception:
        return {"error": "Invalid ID"}
    if result.deleted_count == 0:
        return {"error": "Car not found"}
    return {"message": "Car deleted"}
