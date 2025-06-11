from pydantic import Field, field_validator
from typing import Optional
from pygeorefar.models.Punto import Punto
from pygeorefar.v1.custom_types import Campos, Formato
from pygeorefar.v1.models.unidad_territorial import UnidadTerritorial
from pygeorefar.v1.models.departamento import Departamento
from pygeorefar.v1.models.provincia import Provincia
from pygeorefar.v1.models.municipio import Municipio

class Ubicacion(UnidadTerritorial):
    departamento: Optional[Departamento] = Field(None)
    provincia: Optional[Provincia] = Field(None)
    municipio: Optional[Municipio] = Field(None)

    class Params(UnidadTerritorial.Params):
        lat: float = Field(None, description="Latitud del punto de interés")
        lon: float = Field(None, description="Longitud del punto de interés")
        
        # Campos opcionales
        campos: Optional[Campos|str] = Field(None, description="Campos adicionales a incluir en la respuesta")
        aplanar: Optional[bool] = Field(None, description="Si se deben aplanar los campos anidados")
        formato: Optional[Formato] = Field(None, description="Formato de la respuesta (json, geojson, csv, xml)")

        @field_validator('campos')
        @classmethod
        def validate_campos(cls, value):
            if isinstance(value, Campos) or not value:
                return value
            if not isinstance(value, str):
                raise ValueError("campos debe ser una cadena de texto")
            
            parent_class = globals()[cls.__qualname__.split('.')[0]]
            valid_fields = set(parent_class.model_fields.keys())
            
            fields = [f.strip() for f in value.split(',')]
            invalid = [f for f in fields if f not in valid_fields]
            
            if invalid:
                raise ValueError(f"Campos inválidos: {', '.join(invalid)}")
            return value