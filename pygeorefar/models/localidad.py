from .provincia import Provincia
from .departamento import Departamento
from .localidad_censal import LocalidadCensal
from .unidad_territorial import UnidadTerritorial
from .params import BaseParams
from .gobierno_local import GobiernoLocal

from typing import Optional

from pydantic import Field

class Localidad(UnidadTerritorial):
    provincia: Optional[Provincia] = Field(None, description="Provincia a la que pertenece la localidad")
    gobierno_local: Optional[GobiernoLocal] = Field(None, description="Gobierno local al que pertenece")
    departamento: Optional[Departamento] = Field(None, description="Departamento al que pertenece la localidad")
    localidad_censal: Optional[LocalidadCensal] = Field(None, description="Localidad censal a la que pertenece la localidad")

    class Params(BaseParams):
        provincia: Optional[str] = Field(None, description="Código, nombre u objeto de la provincia a la que pertenece la localidad")
        gobierno_local: Optional[str] = Field(None, description="Código o nombre del gobierno local")
        departamento: Optional[str] = Field(None, description="Código, nombre u objeto del departamento al que pertenece la localidad")
        localidad_censal: Optional[str] = Field(None, description="Código, nombre u objeto de la localidad censal a la que pertenece la localidad")
        categoria: Optional[str] = Field(None, description="Categoría")
