from src.resources.factory import make_resource
from src.models import (
    Provincia, Departamento, Municipio,
    Localidad, LocalidadCensal, Calle,
    Asentamiento, GeorefInversa
)

RESOURCES = {
    'provincias': Provincia,
    'departamentos': Departamento,
    'municipios': Municipio,
    'localidades': Localidad,
    'localidades-censales': LocalidadCensal,
    'calles': Calle,
    'asentamientos': Asentamiento,
    'ubicacion': GeorefInversa,
}

class GeorefClient:
    def __init__(self):
        for endpoint, model in RESOURCES.items():
            get_fn, post_fn = make_resource(model, endpoint)
            setattr(self, f'get_{endpoint.replace("-", "_")}', get_fn)
            setattr(self, f'post_{endpoint.replace("-", "_")}', post_fn)