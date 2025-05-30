from pydantic import BaseModel

class Centroide(BaseModel):
    lat: float
    lon: float