from pydantic import BaseModel

class Centroide(BaseModel):
    lat: float
    lon: float

    def __str__(self):
        return f"(lat={self.lat}, lon={self.lon})"