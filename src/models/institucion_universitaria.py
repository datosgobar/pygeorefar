from pydantic import BaseModel, Field
from typing import Optional
from .provincia import Provincia
from .departamento import Departamento
from .punto import Punto

class InstitucionUniversitaria(BaseModel):
    """
    Modelo de datos para una institución universitaria.
    """
    id: str = Field(..., description="ID único de la institución")
    nombre: str = Field(..., description="Nombre de la unidad académica")
    domicilio: Optional[str] = Field(None, description="Domicilio de la institución")
    provincia: Optional[Provincia] = Field(None, description="Provincia donde se ubica")
    departamento: Optional[Departamento] = Field(None, description="Departamento donde se ubica")
    universidad: Optional[str] = Field(None, description="Nombre de la universidad")
    unidad_academica: Optional[str] = Field(None, description="Nombre de la unidad académica")
    gestion: Optional[str] = Field(None, description="Tipo de gestión (Estatal/Privada)")
    centroide: Optional[Punto] = Field(None, description="Coordenadas geográficas")
    
    class Params(BaseModel):
        """Parámetros de consulta para buscar instituciones universitarias."""
        id: Optional[str] = Field(None, description="Filtrar por ID")
        nombre: Optional[str] = Field(None, description="Filtrar por nombre")
        provincia: Optional[str] = Field(None, description="Filtrar por provincia")
        departamento: Optional[str] = Field(None, description="Filtrar por departamento")
        universidad: Optional[str] = Field(None, description="Filtrar por universidad")
        gestion: Optional[str] = Field(None, description="Filtrar por tipo de gestión")
        orden: Optional[str] = Field(None, description="Campo para ordenar")
        aplanar: Optional[bool] = Field(None, description="Aplanar resultado")
        campos: Optional[str] = Field(None, description="Campos a incluir")
        max: Optional[int] = Field(None, description="Máximo de resultados")
        inicio: Optional[int] = Field(None, description="Inicio de paginación")
        exacto: Optional[bool] = Field(None, description="Búsqueda exacta")
        formato: Optional[str] = Field(None, description="Formato de respuesta")
