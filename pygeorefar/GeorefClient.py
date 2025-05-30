import requests
from pygeorefar.v1.models.provincia import Provincia

class GeorefClient:
    """Cliente base para la API Georef."""
    def __init__(self):
        self.base_url = 'https://apis.datos.gob.ar/georef/api/'

    def _get(self, endpoint, params=None):
        response = requests.get(self.base_url + endpoint)
        if response.status_code != 200:
            raise GeorefClientExeption(f'Error {response.status_code}: {response.text}')
        return response.json()

    def get_provincias(self, params=None):
        response = self._get('provincias', params=params)
        return [Provincia(**prov) for prov in response.get("provincias", [])]
    
    def get_calle(self, id_calle, params=None):
        response = self._get('calles', params=params)
        return response
    
    def normalizar(self, direccion, params=None):
        response = self._get('domicilios', params=params)
        return response

class GeorefClientV1(GeorefClient):
    """Cliente para la API Georef v1."""
    def __init__(self):
        super().__init__()
        self.base_url += ''

class GeorefClientV2(GeorefClient):
    """Cliente para la API Georef v2."""
    def __init__(self):
        super().__init__()
        self.base_url += 'placeholder/'  # Placeholder para endpoint v2

class GeorefClientExeption(Exception):
    def __init__(self, message):
        super().__init__(message)
        self.message = message

    def __str__(self):
        return f'GeorefClientException: {self.message}'
