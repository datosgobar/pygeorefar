from pydantic import BaseModel, field_validator
from typing import Optional
from pygeorefar.models.Punto import Punto
from pygeorefar.v1.custom_types import Campos, Formato, Orden

class UnidadTerritorial(BaseModel):
    """
    Modelo de datos para una unidad territorial.
    """
    id: str
    nombre: str

    # Campos opcionales
    fuente: Optional[str] = None
    categoria: Optional[str] = None
    centroide: Optional[Punto] = None
    nombre_completo: Optional[str] = None

    @classmethod
    def get_entity_id(cls) -> str:
        """
        Devuelve el ID de la entidad.
        """
        if not isinstance(cls, str) and cls is not None:
            return cls.id
        return cls

    class Params(BaseModel):
        id: Optional[str] = None
        nombre: Optional[str] = None
        interseccion: Optional[str] = None
        orden: Optional[Orden|str] = None
        aplanar: Optional[bool] = None
        campos: Optional[Campos|str] = None
        max: Optional[int]
        inicio: Optional[int]
        exacto: Optional[bool] = None
        formato: Optional[Formato|str] = None
        
        @field_validator('campos')
        @classmethod
        def validate_campos(cls, value):
            if isinstance(value, Campos) or not value:
                return value
            if not isinstance(value, str):
                raise ValueError("campos debe ser una cadena de texto")
            
            parent_class = globals()[cls.__qualname__.split('.')[0]]
            valid_fields = set()
            for base in parent_class.__mro__:
                if hasattr(base, 'model_fields'):
                    valid_fields.update(base.model_fields.keys())
            
            fields = [f.strip() for f in value.split(',')]
            invalid = [f for f in fields if f not in valid_fields]
            
            if invalid:
                raise ValueError(f"Campos inválidos: {', '.join(invalid)}")
            return value

        class Config:
            arbitrary_types_allowed = True

    class Config:
        arbitrary_types_allowed = True

    def __str__(self):
        return f"{self.nombre} ({self.id})"


