from pydantic import BaseModel, Field, field_validator
from typing import Optional

from pygeorefar.v1.custom_types import Campos

from .provincia import Provincia
from .departamento import Departamento
from .localidad_censal import LocalidadCensal

class LimiteCalle(BaseModel):
    derecha: int = Field(None, description="Altura de fin de la calle a la derecha")
    izquierda: int = Field(None, description="Altura de fin de la calle a la izquierda")

class Altura(BaseModel):
    inicio: LimiteCalle = Field(None, description="Altura de inicio de la calle")
    fin: LimiteCalle = Field(None, description="Altura de fin de la calle")

class Calle(BaseModel):
    id: str = Field(None, description="ID de la calle")
    nombre: str = Field(None, description="Nombre de la calle")

    # Campos opcionales
    altura: Optional[Altura] = Field(None, description="Altura de la calle")
    categoria: Optional[str] = Field(None, description="Categoría de la calle")
    departamento: Optional[Departamento] = Field(None, description="Departamento al que pertenece la calle")
    localidad_censal: Optional[LocalidadCensal] = Field(None, description="Localidad censal a la que pertenece la calle")
    nomenclatura: Optional[str] = Field(None, description="Nomenclatura de la calle")
    provincia: Optional[Provincia] = Field(None, description="Provincia a la que pertenece la calle")
    fuente: Optional[str] = Field(None, description="Fuente de los datos de la calle")


    class Params(BaseModel):
        # Parámetros para la búsqueda de calles
        id: Optional[str] = Field(None, description="ID de la calle")
        nombre: Optional[str] = Field(None, description="Nombre de la calle")
        categoria: Optional[str] = Field(None, description="Categoría de la calle")
        departamento: Optional[str] = Field(None, description="Código, nombre u objeto del departamento al que pertenece la calle")
        localidad_censal: Optional[str] = Field(None, description="Código, nombre u objeto de la localidad censal a la que pertenece la calle")
        provincia: Optional[str] = Field(None, description="Código, nombre u objeto de la provincia a la que pertenece la calle")
        campos: Optional[str] = Field(None, description="Campos adicionales a incluir en la respuesta")
        aplanar: Optional[str] = Field(None, description="Campos adicionales a incluir en la respuesta")
        max: Optional[str] = Field(None, description="Campos adicionales a incluir en la respuesta")
        inicio: Optional[str] = Field(None, description="Campos adicionales a incluir en la respuesta")
        exacto: Optional[str] = Field(None, description="Campos adicionales a incluir en la respuesta")
        formato: Optional[str] = Field(None, description="Campos adicionales a incluir en la respuesta")
        orden: Optional[str] = Field(None, description="Campos adicionales a incluir en la respuesta")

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