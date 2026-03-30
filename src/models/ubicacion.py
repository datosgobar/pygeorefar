from pydantic import Field
from typing import Optional


from .unidad_territorial import UnidadTerritorial
from .departamento import Departamento
from .provincia import Provincia
from .municipio import Municipio

class Ubicacion(UnidadTerritorial):
    departamento: Optional[Departamento] = Field(None)
    provincia: Optional[Provincia] = Field(None)
    municipio: Optional[Municipio] = Field(None)

    class Params(UnidadTerritorial.Params):
        lat: Optional[float] = Field(None, description="Latitud del punto de interés")
        lon: Optional[float] = Field(None, description="Longitud del punto de interés")