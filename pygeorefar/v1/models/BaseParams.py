from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import Literal, Optional

from pygeorefar.v1.custom_types import Campos, Orden

class BaseParams(BaseModel):
        model_config = ConfigDict(arbitrary_types_allowed = True)

        # Parámetros para búsqueda
        id: Optional[str] = Field(None, description="ID único de la entidad")
        nombre: Optional[str] = Field(None, description="Nombre de la entidad")
        aplanar: Optional[bool] = Field(None, description="Aplanar la respuesta")
        max: Optional[str] = Field(None, description="Máximo número de resultados a devolver")
        inicio: Optional[str] = Field(None, description="Número de inicio para paginación")
        exacto: Optional[bool] = Field(None, description="Buscar coincidencias exactas")

        campos: Optional[str] = Field(None, description="Campos a incluir en la respuesta")
        formato: Optional[Literal["json","geojson","csv","xml"]] = Field(None, description="Formato de la respuesta")
        orden: Optional[Literal["id", "nombre"]] =  Field(None, description="Orden de los resultados")

        def __dict__(self):
            """
            Devuelve un diccionario con los atributos de los parámetros de búsqueda.
            """
            ret = dict()
            campos_valores = self.__dict__
            for campo, valor in campos_valores.items():
                if valor is not None:
                    ret[campo] = valor if not isinstance(valor, int) else str(valor)
            return ret

        @field_validator('campos')
        @classmethod
        def validate_campos(cls, value):
            if isinstance(value, Campos) or not value:
                return value
            if not isinstance(value, str):
                raise ValueError("campos debe ser una cadena de texto, lista o elemento de Campos")
            if isinstance(value, list):
                value = ','.join(value)

            class_name = cls.__qualname__.split('.')[0]
            try:
                parent_class = globals()[class_name]
            except KeyError:
                import sys
                current_module = sys.modules[cls.__module__]
                parent_class = getattr(current_module, class_name)
            valid_fields = set()

            for base in parent_class.__mro__:
                if hasattr(base, 'model_fields'):
                    valid_fields.update(base.model_fields.keys())

            valid_fields.update(Campos.values())

            fields = [f.strip() for f in value.split(',')]
            invalid = [f for f in fields if f not in valid_fields and f not in Campos.mro()]

            if invalid:
                raise ValueError(f"Campos inválidos: {', '.join(invalid)}")
            return fields