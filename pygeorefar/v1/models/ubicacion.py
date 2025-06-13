from pydantic import Field
from typing import Optional

from .UnidadTerritorial import UnidadTerritorial
from .Departamento import Departamento
from .Provincia import Provincia
from .Municipio import Municipio

class Ubicacion(UnidadTerritorial):
    departamento: Optional[Departamento] = Field(None)
    provincia: Optional[Provincia] = Field(None)
    municipio: Optional[Municipio] = Field(None)

    class Params(UnidadTerritorial.Params):
        lat: float = Field(None, description="Latitud del punto de interés")
        lon: float = Field(None, description="Longitud del punto de interés")