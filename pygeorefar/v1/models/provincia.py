from pygeorefar.v1.models import UnidadTerritorial

from pydantic import BaseModel, Field
from typing import List, Optional

class Provincia(BaseModel, UnidadTerritorial):
    # Campos opcionales
    iso_id: Optional[str] = Field(None, description="ID ISO de la provincia")

class ProvinciasResponse(BaseModel):
    provincias: List[Provincia] = Field(..., description="Lista de provincias")
    total: int = Field(..., description="Total de provincias encontradas")