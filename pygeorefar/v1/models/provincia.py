from .unidad_territorial import UnidadTerritorial

from pydantic import Field
from typing import Optional

class Provincia(UnidadTerritorial):
    # Campos opcionales
    iso_id: Optional[str] = Field(None, description="ID ISO de la provincia")
    iso_nombre: Optional[str] = Field(None, description="Nombre ISO de la provincia")

    def __str__(self):
        return f"{self.nombre} ({self.id})"

    class Params(UnidadTerritorial.Params):
        """Parámetros de consulta para buscar provincias."""
        pass