from pydantic import BaseModel, Field
from typing import List, Optional

from pygeorefar.models import Provincia, LocalidadCensal, Departamento

class LimiteCalle(BaseModel):
    derecha: int = Field(..., description="Altura de fin de la calle a la derecha")
    izquierda: int = Field(..., description="Altura de fin de la calle a la izquierda")

class Altura(BaseModel):
    inicio: LimiteCalle = Field(..., description="Altura de inicio de la calle")
    fin: LimiteCalle = Field(..., description="Altura de fin de la calle")

class Calle(BaseModel):
    id: str = Field(..., description="ID de la calle")
    nombre: str = Field(..., description="Nombre de la calle")

    # Campos opcionales
    altura: Optional[Altura] = Field(None, description="Altura de la calle")
    categoria: Optional[str] = Field(None, description="Categoría de la calle")
    departamento: Optional[Departamento] = Field(None, description="Departamento al que pertenece la calle")
    localidad_censal: Optional[LocalidadCensal] = Field(None, description="Localidad censal a la que pertenece la calle")
    nomenclatura: Optional[str] = Field(None, description="Nomenclatura de la calle")
    provincia: Optional[Provincia] = Field(None, description="Provincia a la que pertenece la calle")
    fuente: Optional[str] = Field(None, description="Fuente de los datos de la calle")
    
    class Config:
        orm_mode = True
