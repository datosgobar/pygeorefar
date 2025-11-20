import requests

class GeorefClient:
    """Cliente base para la API Georef."""
    def __init__(self):
        self.base_url = 'https://apis.datos.gob.ar/georef/api/v2.0/api/'
        # TODO: agregar handler de TOKEN en env o como parametro    

    def _clean_params(self, params):
        """Limpia los parámetros eliminando aquellos con valor None."""
        if params is None:
            return {}
        return {k: v for k, v in dict(params).items() if v is not None}

    def _get(self, endpoint, params=None):
        response = requests.get(self.base_url + endpoint, params=self._clean_params(params))
        if response.status_code != 200:
            raise GeorefClientExeption(f'Error {response.status_code}: {response.text}')
        return response.json()

    def _validate_params(self, params, model):
        if params is not None and (not isinstance(params, model.Params) or not isinstance(params, dict)):
            raise ValueError(f"Los parámetros deben ser una instancia de {type(model)}.Params o None.")
        if params is dict:
            params = model.Params(**params)
        return params

    def _get_items(self, endpoint, params=None):
        try:
            model_name = self.config[self.api_version][endpoint]['model']
        except KeyError:
            raise ValueError(f"Endpoint '{endpoint}' no encontrado para la versión de API '{self.api_version}'.")

        model = self.__getattribute__(model_name)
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
