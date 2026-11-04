import warnings

import requests
from .models.provincia import Provincia
from .models.departamento import Departamento
from .models.municipio import Municipio
from .models.localidad import Localidad
from .models.localidad_censal import LocalidadCensal
from .models.calle import Calle
from .models.asentamiento import Asentamiento
from .models.ubicacion import Ubicacion
from .models.gobierno_local import GobiernoLocal
from .models.aglomerado import Aglomerado
from .models.fraccion_censal import FraccionCensal
from .models.radio_censal import RadioCensal
from .models.direccion_normalizada import DireccionNormalizada
from .models.establecimiento_educativo import EstablecimientoEducativo
from .models.institucion_universitaria import InstitucionUniversitaria

class GeorefClient:
    """Cliente base para la API Georef."""
    
    # Mapeo de endpoints a clases modelo
    ENDPOINT_MODELS = {
        'provincias': Provincia,
        'departamentos': Departamento,
        'municipios': Municipio,
        'localidades': Localidad,
        'localidades_censales': LocalidadCensal,
        'calles': Calle,
        'asentamientos': Asentamiento,
        'ubicacion': Ubicacion,
        'gobiernos_locales': GobiernoLocal,
        'aglomerados': Aglomerado,
        'fracciones_censales': FraccionCensal,
        'radios_censales': RadioCensal,
        'direcciones': DireccionNormalizada,
        'establecimientos_educativos': EstablecimientoEducativo,
        'instituciones_universitarias': InstitucionUniversitaria,
    }

    # Mapeo de claves internas a segmentos URL (para endpoints que requieren guiones)
    ENDPOINT_URL_SEGMENTS = {
        'gobiernos_locales': 'gobiernos-locales',
        'localidades_censales': 'localidades-censales',
        'fracciones_censales': 'fracciones-censales',
        'radios_censales': 'radios-censales',
        'establecimientos_educativos': 'establecimientos-educativos',
        'instituciones_universitarias': 'instituciones-universitarias',
    }
    
    DEFAULT_BASE_URL = 'https://apis.datos.gob.ar/georef/api/v2.0/'

    def __init__(self, jwt_token: str = None, base_url: str = DEFAULT_BASE_URL, timeout: float = 30):
        """
        Args:
            jwt_token: Token JWT opcional para organismos de la APN que requieran
                       mayor cuota de uso. Ver https://datosgobar.github.io/georef-ar-api/jwt-token/
            base_url: URL base de la API (por ejemplo, .../api/v2.1/ o una instancia propia).
            timeout: Timeout en segundos para cada request.
        """
        self.base_url = base_url if base_url.endswith('/') else base_url + '/'
        self.timeout = timeout
        self._headers = {'Authorization': f'Bearer {jwt_token}'} if jwt_token else {}

    def _clean_params(self, params):
        """Serializa los parámetros con dump_params() (omite None y False, True como "true")."""
        if params is None:
            return {}
        return params.dump_params()

    def _url(self, endpoint):
        return f"{self.base_url}{self.ENDPOINT_URL_SEGMENTS.get(endpoint, endpoint)}"

    def _handle(self, response):
        if response.status_code != 200:
            try:
                errores = response.json().get('errores')
            except ValueError:
                errores = None
            raise GeorefClientException(f'Error {response.status_code}: {response.text}',
                                        status_code=response.status_code, errores=errores)
        if response.headers.get('Deprecation') == 'true':
            warnings.warn(f"Georef: {response.headers.get('Warning', 'endpoint obsoleto')}",
                          DeprecationWarning, stacklevel=5)
        return response.json()

    def _get(self, endpoint, params=None):
        response = requests.get(self._url(endpoint), params=self._clean_params(params),
                                headers=self._headers, timeout=self.timeout)
        return self._handle(response)

    def _post(self, endpoint, payload):
        response = requests.post(self._url(endpoint), json=payload,
                                 headers=self._headers, timeout=self.timeout)
        return self._handle(response)

    def _validate_params(self, params, model):
        if params is None:
            return None
        if isinstance(params, dict):
            params = model.Params(**params)
        elif not isinstance(params, model.Params):
            raise ValueError(f"Los parámetros deben ser una instancia de {model.__name__}.Params o un diccionario.")
        return params

    def _get_items(self, endpoint, params=None):
        if endpoint not in self.ENDPOINT_MODELS:
            raise ValueError(f"Endpoint '{endpoint}' no soportado. Endpoints disponibles: {list(self.ENDPOINT_MODELS.keys())}")
        
        model = self.ENDPOINT_MODELS[endpoint]
        params = self._validate_params(params, model)
        response = self._get(endpoint, params=params)

        # El endpoint 'ubicacion' devuelve un objeto único, no una lista
        if endpoint == 'ubicacion':
            obj = response.get('ubicacion')
            if obj is None:
                return []
            return [model(**obj)]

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
    
    def get_gobiernos_locales(self, params = None):
        return self._get_items('gobiernos_locales', params)
    
    def get_aglomerados(self, params = None):
        return self._get_items('aglomerados', params)
    
    def get_fracciones_censales(self, params = None):
        return self._get_items('fracciones_censales', params)
    
    def get_radios_censales(self, params = None):
        return self._get_items('radios_censales', params)
    
    def get_direcciones(self, params = None):
        return self._get_items('direcciones', params)
    
    def get_establecimientos_educativos(self, params = None):
        return self._get_items('establecimientos_educativos', params)
    
    def get_instituciones_universitarias(self, params = None):
        return self._get_items('instituciones_universitarias', params)
    
    def get_georef_inversa(self, params = None):
        return self._get_items('ubicacion', params)
    
    def _post_bulk(self, endpoint, queries, model_class):
        """
        Método genérico para realizar búsquedas en lote (POST).
        
        Args:
            endpoint: Nombre del endpoint (ej: 'provincias')
            queries: Lista de diccionarios con parámetros de búsqueda
            model_class: Clase del modelo asociado (ej: Provincia)
        
        Returns:
            Lista de resultados por cada query
        """
        if endpoint not in self.ENDPOINT_MODELS:
            raise ValueError(f"Endpoint '{endpoint}' no soportado.")
        
        # Validar cada query
        validated_queries = []
        for query in queries:
            params = self._validate_params(query, model_class)
            validated_queries.append(params.dump_params() if params else {})

        response_data = self._post(endpoint, {endpoint: validated_queries})
        
        # Parsear resultados
        all_results = []
        if 'resultados' in response_data:
            for result in response_data['resultados']:
                items = result.get(endpoint, [])
                parsed_items = [model_class(**item) for item in items]
                all_results.append(parsed_items)
        
        return all_results
    
    # Métodos POST para búsquedas en lote
    def post_provincias(self, queries):
        """POST búsqueda en lote de provincias."""
        return self._post_bulk('provincias', queries, Provincia)
    
    def post_departamentos(self, queries):
        """POST búsqueda en lote de departamentos."""
        return self._post_bulk('departamentos', queries, Departamento)
    
    def post_municipios(self, queries):
        """POST búsqueda en lote de municipios."""
        return self._post_bulk('municipios', queries, Municipio)
    
    def post_localidades(self, queries):
        """POST búsqueda en lote de localidades."""
        return self._post_bulk('localidades', queries, Localidad)
    
    def post_localidades_censales(self, queries):
        """POST búsqueda en lote de localidades censales."""
        return self._post_bulk('localidades_censales', queries, LocalidadCensal)
    
    def post_calles(self, queries):
        """POST búsqueda en lote de calles."""
        return self._post_bulk('calles', queries, Calle)
    
    def post_asentamientos(self, queries):
        """POST búsqueda en lote de asentamientos."""
        return self._post_bulk('asentamientos', queries, Asentamiento)
    
    def post_gobiernos_locales(self, queries):
        """POST búsqueda en lote de gobiernos locales."""
        return self._post_bulk('gobiernos_locales', queries, GobiernoLocal)
    
    def post_aglomerados(self, queries):
        """POST búsqueda en lote de aglomerados."""
        return self._post_bulk('aglomerados', queries, Aglomerado)
    
    def post_fracciones_censales(self, queries):
        """POST búsqueda en lote de fracciones censales."""
        return self._post_bulk('fracciones_censales', queries, FraccionCensal)
    
    def post_radios_censales(self, queries):
        """POST búsqueda en lote de radios censales."""
        return self._post_bulk('radios_censales', queries, RadioCensal)
    
    def post_direcciones(self, queries):
        """POST normalización en lote de direcciones."""
        return self._post_bulk('direcciones', queries, DireccionNormalizada)
    
    def post_establecimientos_educativos(self, queries):
        """POST búsqueda en lote de establecimientos educativos."""
        return self._post_bulk('establecimientos_educativos', queries, EstablecimientoEducativo)
    
    def post_instituciones_universitarias(self, queries):
        """POST búsqueda en lote de instituciones universitarias."""
        return self._post_bulk('instituciones_universitarias', queries, InstitucionUniversitaria)
    
    def post_ubicacion(self, queries):
        """POST georreferencia inversa en lote para puntos."""
        # El body usa la clave 'ubicaciones' y cada resultado trae un objeto único.
        validated_queries = [self._validate_params(q, Ubicacion).dump_params() for q in queries]
        response_data = self._post('ubicacion', {'ubicaciones': validated_queries})
        all_results = []
        if 'resultados' in response_data:
            for result in response_data['resultados']:
                all_results.append(Ubicacion(**result.get('ubicacion', {})))
        
        return all_results
    
class GeorefClientException(Exception):
    def __init__(self, message, status_code=None, errores=None):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.errores = errores  # lista 'errores' de la respuesta de la API, si la hay

    def __str__(self):
        return f'GeorefClientException: {self.message}'
