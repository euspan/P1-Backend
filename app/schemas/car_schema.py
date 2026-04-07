from pydantic import BaseModel
from typing import Optional

class Car(BaseModel):
    brand: str
    model: str
    year: int
    color: str

class CarResponse(Car):
    id: str
