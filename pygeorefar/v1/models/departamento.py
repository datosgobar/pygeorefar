from pygeorefar.v1.models.unidad_territorial import UnidadTerritorial

from pydantic import BaseModel
from typing import Optional

class Departamento(BaseModel, UnidadTerritorial):
    """
    Modelo de datos para un departamento.
    """

    # Campos opcionales
    iso_id: Optional[str] = None
    
    class Config:
        orm_mode = True

    def __str__(self):
        return f"{self.nombre} ({self.codigo})"