from .unidad_territorial import UnidadTerritorial
from .params import BaseParams
from .provincia import Provincia
from .departamento import Departamento
from .localidad_censal import LocalidadCensal
from .gobierno_local import GobiernoLocal

from pydantic import Field
from typing import Optional

class Asentamiento(UnidadTerritorial):
    """
    Modelo de datos para un asentamiento.
    """
    # Campos opcionales
    gobierno_local: Optional[GobiernoLocal] = Field(None, description="Gobierno local al que pertenece")
    provincia: Optional[Provincia] = Field(None, description="Provincia a la que pertenece al asentamiento")
    departamento: Optional[Departamento] = Field(None, description="Departamento al que pertenece al asentamiento")
    localidad_censal: Optional[LocalidadCensal] = Field(None, description="Localidad censal a la que pertenece al asentamiento")
    
    class Params(BaseParams):
        """Parámetros de consulta para buscar asentamientos."""
        gobierno_local: Optional[str] = Field(None, description="Código o nombre del gobierno local")
        provincia: Optional[str] = Field(None, description="Nombre de la provincia a la que pertenece el asentamiento")
        departamento: Optional[str] = Field(None, description="Nombre del departamento al que pertenece el asentamiento")
        localidad_censal: Optional[str] = Field(None, description="Nombre de la localidad censal a la que pertenece el asentamiento")
        categoria: Optional[str] = Field(None, description="Categoría")
