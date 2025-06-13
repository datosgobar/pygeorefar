from pydantic import Field
from typing import Optional

from .UnidadTerritorial import UnidadTerritorial
from .Provincia import Provincia

class Departamento(UnidadTerritorial):
    """
    Modelo de datos para un departamento.
    """
    provincia: Optional[Provincia] = Field(None, description="Provincia a la que pertenece el departamento")

    def __str__(self):
        return super().__str__() + self.provincia.__str__()

    class Params(UnidadTerritorial.Params):
        """Parámetros de consulta para buscar municipios."""
        provincia: Optional[str] = Field(None, description="ID de la provincia a la que pertenece el municipio")
