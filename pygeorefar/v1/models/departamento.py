from pygeorefar.v1.models.unidad_territorial import UnidadTerritorial

from typing import Optional

class Departamento(UnidadTerritorial):
    """
    Modelo de datos para un departamento.
    """

    # Campos opcionales
    iso_id: Optional[str] = None
    

    def __str__(self):
        return f"{self.nombre} ({self.codigo})"