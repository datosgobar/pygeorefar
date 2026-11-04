from pydantic import Field

from typing import Optional
from .provincia import Provincia
from .gobierno_local import GobiernoLocal
from .departamento import Departamento
from .unidad_territorial import UnidadTerritorial
from .params import BaseParams

class LocalidadCensal(UnidadTerritorial):
    """Modelo de datos para una localidad censal."""
    provincia: Optional[Provincia] = Field(None, description="Provincia a la que pertenece la localidad censal")
    gobierno_local: Optional[GobiernoLocal] = Field(None, description="Gobierno local al que pertenece")
    departamento: Optional[Departamento] = Field(None, description="Departamento al que pertenece la localidad censal")

    class Params(BaseParams):
        """Parámetros de consulta para buscar localidades censales."""
        provincia: Optional[str] = Field(None, description="Nombre, ID u objeto de la provincia a la que pertenece la localidad censal")
        gobierno_local: Optional[str] = Field(None, description="Código o nombre del gobierno local")
        departamento: Optional[str] = Field(None, description="Nombre, ID u objeto del departamento al que pertenece la localidad censal")