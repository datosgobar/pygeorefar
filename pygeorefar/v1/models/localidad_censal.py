from pydantic import BaseModel
from typing import Optional
from pygeorefar.v1.models import UnidadTerritorial

class LocalidadCensal(BaseModel, UnidadTerritorial):
    """
    Modelo de datos para una localidad censal.
    """

    # Campos opcionales
    codigo: Optional[str] = None
    codigo_iso: Optional[str] = None

    class Config:
        orm_mode = True