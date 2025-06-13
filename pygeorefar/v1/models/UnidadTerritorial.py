from pydantic import BaseModel, ConfigDict, Field
from typing import Optional
from pygeorefar.models.Punto import Punto
from pygeorefar.v1.models.BaseParams import BaseParams

class UnidadTerritorial(BaseModel):
    """
    Modelo de datos para una unidad territorial.
    """
    model_config = ConfigDict(arbitrary_types_allowed = True)

    id:  str = Field(..., description="ID único de la unidad territorial")
    nombre: str = Field(..., description="Nombre de la unidad territorial")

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

    class Params(BaseParams):
        model_config = ConfigDict(arbitrary_types_allowed = True)

        interseccion: Optional[str] = Field(None, description="Intersección con otra unidad territorial")
    
    def __str__(self):
        return str({key: value for key, value in self.__dict__.items() if value is not None})

    def __repr__(self):
        return self.__str__()
    
    def __dict__(self):
        """
        Devuelve un diccionario con los atributos de la unidad territorial.
        """
        ret = dict()
        campos_valores = self.__dict__
        for campo, valor in campos_valores.items():
            ret[campo] = valor.__str__ if valor is not isinstance(valor, int) else valor


