from pydantic import BaseModel, ConfigDict, Field
from typing import Optional

from .params import CommonParams
from .departamento import Departamento
from .provincia import Provincia
from .gobierno_local import GobiernoLocal


class Ubicacion(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")

    departamento: Optional[Departamento] = Field(None)
    provincia: Optional[Provincia] = Field(None)
    gobierno_local: Optional[GobiernoLocal] = Field(None)
    lat: Optional[float] = Field(None, description="Latitud del punto")
    lon: Optional[float] = Field(None, description="Longitud del punto")

    class Params(CommonParams):
        lat: float = Field(..., description="Latitud del punto de interés")
        lon: float = Field(..., description="Longitud del punto de interés")
        division: Optional[str] = Field(None, description="Divisiones a incluir en la respuesta")
