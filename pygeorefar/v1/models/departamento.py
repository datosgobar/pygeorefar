from pygeorefar.v1.models.unidad_territorial import UnidadTerritorial
from pygeorefar.v1.models.provincia import Provincia
from pydantic import Field, field_validator
from typing import Optional

class Departamento(UnidadTerritorial):
    """
    Modelo de datos para un departamento.
    """
    provincia: Optional[Provincia] = Field(None, description="Provincia a la que pertenece el departamento")

    class Params(UnidadTerritorial.Params):
        """Parámetros de consulta para buscar municipios."""
        provincia: Optional[str] = Field(None, description="ID de la provincia a la que pertenece el municipio")

        @field_validator("provincia", mode="before")
        @classmethod
        def map_objetos_a_ids(cls, v):
            return super().get_entity_id(v)

    def __str__(self):
        return super().__str__() + (" - " + self.provincia.nombre) if self.provincia else ''