from pydantic import BaseModel
from typing import Optional
from pygeorefar.models.centroide import Centroide

class UnidadTerritorial(BaseModel):
    """
    Modelo de datos para una unidad territorial.
    """
    id: str
    nombre: str

    # Campos opcionales
    fuente: Optional[str] = None
    categoria: Optional[str] = None
    centroide: Optional[Centroide] = None
    nombre_completo: Optional[str] = None

    class Config:
        orm_mode = True

    def __str__(self):
        return f"{self.nombre} ({self.id})"