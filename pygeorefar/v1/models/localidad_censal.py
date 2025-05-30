from typing import Optional
from pygeorefar.v1.models.unidad_territorial import UnidadTerritorial

class LocalidadCensal(UnidadTerritorial):
    """
    Modelo de datos para una localidad censal.
    """

    # Campos opcionales
    codigo: Optional[str] = None
    codigo_iso: Optional[str] = None
