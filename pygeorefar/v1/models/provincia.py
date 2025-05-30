from .unidad_territorial import UnidadTerritorial

from pydantic import BaseModel, Field
from typing import List, Optional

class Provincia(UnidadTerritorial):
    # Campos opcionales
    iso_id: Optional[str] = Field(None, description="ID ISO de la provincia")

    def __str__(self):
        return f"{self.nombre} ({self.id})"

class ProvinciasResponse(BaseModel):
    provincias: List[Provincia] = Field(..., description="Lista de provincias")
    total: int = Field(..., description="Total de provincias encontradas")
