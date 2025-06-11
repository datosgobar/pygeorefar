from importlib import import_module
import requests

class GeorefClient:
    """Cliente base para la API Georef."""
    def __init__(self, api_version='v1'):
        self.base_url = 'https://apis.datos.gob.ar/georef/api/'
        self.api_version = api_version
        if api_version not in ['v1', 'v2']:
            raise ValueError("Versión de API no soportada. Valores disponibles: v1 y v2.")

        if api_version == 'v1':
            self.base_url += 'v1/'
        elif api_version == 'v2':
            self.base_url += '[placeholder]/'
        
        self.models = self._load_models()
    
    def _load_models(self):
        try:
            # Mapeo de versiones a módulos de modelos
            model_mapping = {
                "v1": "models.v1.models",
                "v2": "models.v2.models"
            }
            
            if self.api_version not in model_mapping:
                raise ValueError(f"Versión de API no soportada: {self.api_version}")
            
            # Importa dinámicamente el módulo de modelos
            return import_module(model_mapping[self.api_version])
        except ImportError as e:
            raise ImportError(f"Error al cargar los modelos para la versión {self.api_version}: {str(e)}")

    def _get_model(self, model_name):
        """Obtiene un modelo por su nombre."""
        try:
            return getattr(self.models, model_name)
        except AttributeError:
            raise ValueError(f"Modelo no encontrado: {model_name}")

    def _get(self, endpoint, params=None):
        response = requests.get(self.base_url + endpoint)
        if response.status_code != 200:
            raise GeorefClientExeption(f'Error {response.status_code}: {response.text}')
        return response.json()

    def _validate_params(self, params, model):
        if params is not None and not isinstance(params, model.Params):
            raise ValueError(f"Los parámetros deben ser una instancia de {type(model)}.Params o None.")
        return True

    def _get_items(self, model_name, endpoint, key, params=None):
        model = self._get_model(model_name)
        self._validate_params(params, model)
        response = self._get(endpoint, params=params)
        items = response.get(key, [])
        return [self._get_model(model_name)(**item) for item in items]


    def get_provincias(self, params = None):
        return self._get_items('Provincia', 'provincias', 'provincias', params)

    def get_calles(self, id_calle, params=None):
        return self._get_items('Calle', 'calles', 'calles', params)

    def get_municipios(self, params=None):
        return self._get_items('Municipio', 'municipios', 'municipios', params)

    def get_departamentos(self, params=None):
        return self._get_items('Departamento', 'departamentos', 'departamentos', params)
    
    def get_localidades(self, params=None):
        return self._get_items('Localidad', 'localidades', 'localidades', params)

    def get_localidades_censales(self, params=None):
        return self._get_items('LocalidadCensal', 'localidades_censales', 'localidades_censales', params)

    def normalizar(self, direccion, params=None):
        response = self._get('domicilios', params=params)
        return response

class GeorefClientExeption(Exception):
    def __init__(self, message):
        super().__init__(message)
        self.message = message

    def __str__(self):
        return f'GeorefClientException: {self.message}'
