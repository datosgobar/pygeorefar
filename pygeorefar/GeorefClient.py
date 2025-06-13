import importlib
import requests

import yaml

with open("config.yaml", "r") as file:
    config = yaml.safe_load(file)

class GeorefClient:
    """Cliente base para la API Georef."""
    def __init__(self, api_version='v1'):
        self.base_url = 'https://apis.datos.gob.ar/georef/api/'
        self.api_version = api_version
        if api_version not in ['v1', 'v2']:
            raise ValueError("Versión de API no soportada. Valores disponibles: v1 y v2.")
        
        self.base_url += config[api_version]['path']
        
        self.models = self._load_models()
    
    def _load_models(self):
        # TODO: agregar diferenciación por versión de API
        """Carga los modelos según la versión de API"""
        models = ['Provincia', 'Departamento', 'Municipio', 'Localidad', 'LocalidadCensal', 'Calle', 'Asentamiento', 'GeorefInversa']

        for model_name in models:
            try:
                module = importlib.import_module(f'pygeorefar.{self.api_version}.models.{model_name}')
                model_class = getattr(module, model_name)
                setattr(self, model_name, model_class)
            except (ImportError, AttributeError) as e:
                print(f"Warning: No se pudo cargar {model_name} para {self.api_version}: {e}")

    def _get_model(self, model_name):
        """Obtiene un modelo por su nombre."""
        try:
            return getattr(self.models, model_name)
        except AttributeError:
            raise ValueError(f"Modelo no encontrado: {model_name}")

    def _get(self, endpoint, params=None):
        response = requests.get(self.base_url + endpoint, params.__dict__)
        if response.status_code != 200:
            raise GeorefClientExeption(f'Error {response.status_code}: {response.text}')
        return response.json()

    def _validate_params(self, params, model):
        if params is not None and not isinstance(params, model.Params):
            raise ValueError(f"Los parámetros deben ser una instancia de {type(model)}.Params o None.")
        return True

    def _get_items(self, endpoint, params=None):
        try:
            model_name = config[self.api_version][endpoint]['model']
        except KeyError:
            raise ValueError(f"Endpoint '{endpoint}' no encontrado para la versión de API '{self.api_version}'.")
        
        model = self.__getattribute__(model_name)
        self._validate_params(params, model)
        response = self._get(endpoint, params=params)
        items = response.get(endpoint, [])
        return [model(**item) for item in items]

    def get_provincias(self, params = None):
        return self._get_items('provincias', params)
    
    def get_departamentos(self, params = None):
        return self._get_items('departamentos', params)
    
    def get_municipios(self, params = None):
        return self._get_items('municipios', params)
    
    def get_localidades(self, params = None):
        return self._get_items('localidades', params)
    
    def get_localidades_censales(self, params = None):  
        return self._get_items('localidades_censales', params)

    def get_calles(self, params = None):
        return self._get_items('calles', params)
    
    def get_asentamientos(self, params = None):
        return self._get_items('asentamientos', params)
    
    def get_georef_inversa(self, params = None):
        return self._get_items('georef_inversa', params)
    
class GeorefClientExeption(Exception):
    def __init__(self, message):
        super().__init__(message)
        self.message = message

    def __str__(self):
        return f'GeorefClientException: {self.message}'
