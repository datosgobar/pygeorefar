from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import Literal, Optional

from .custom_types import Campos


class CommonParams(BaseModel):
    """Parámetros comunes a todos los endpoints, incluido /ubicacion."""
    model_config = ConfigDict(extra="forbid")

    aplanar: Optional[bool] = Field(None, description="Aplanar la respuesta")
    campos: Optional[str] = Field(None, description="Campos a incluir: 'basico', 'estandar', 'completo' o lista separada por comas")

    @field_validator('campos', mode='before')
    @classmethod
    def join_campos(cls, value):
        # La API exige un único string separado por comas (GET rechaza parámetros repetidos, POST rechaza listas).
        # ponytail: los nombres de campo los valida la API (acepta anidados como 'provincia.nombre').
        if isinstance(value, Campos):
            return value.value
        if isinstance(value, (list, tuple)):
            return ','.join(v.value if isinstance(v, Campos) else str(v) for v in value)
        return value

    def dump_params(self):
        """Serializa para la API: omite None y False, y manda True como 'true'.

        Georef trata cualquier booleano presente como verdadero (incluso 'false'),
        así que un False solo se puede expresar omitiendo el parámetro.
        """
        data = self.model_dump(exclude_none=True, mode='json')
        return {k: ('true' if v is True else v) for k, v in data.items() if v is not False}


class BaseParams(CommonParams):
    """Parámetros de búsqueda compartidos por los endpoints de entidades."""
    id: Optional[str] = Field(None, description="ID único de la entidad (acepta varios separados por coma)")
    nombre: Optional[str] = Field(None, description="Nombre de la entidad")
    max: Optional[int] = Field(None, ge=1, le=5000, description="Máximo número de resultados a devolver")
    inicio: Optional[int] = Field(None, ge=0, le=10000, description="Número de inicio para paginación")
    exacto: Optional[bool] = Field(None, description="Buscar coincidencias exactas")
    orden: Optional[Literal["id", "nombre"]] = Field(None, description="Orden de los resultados")
