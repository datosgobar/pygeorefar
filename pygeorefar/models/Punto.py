from pydantic import BaseModel

class Punto(BaseModel):
    lat: float
    lon: float

    def __str__(self):
        return f"(lat={self.lat}, lon={self.lon})"
    
    def tuple(self) -> tuple[float, float]:
        """
        Convierte el punto a una tupla (latitud, longitud).
        :return: Tupla con latitud y longitud.
        """
        return (self.lat, self.lon)