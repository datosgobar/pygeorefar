import requests

BASE_URL = 'https://apis.datos.gob.ar/georef/api/v2.0/'

def _clean_params(params):
    if params is None:
        return {}
    return {k: v for k, v in dict(params).items() if v is not None}

def get(endpoint, params=None):
    response = requests.get(f'{BASE_URL}{endpoint}', params=_clean_params(params))
    if response.status_code != 200:
        raise GeorefClientException(f'Error {response.status_code}: {response.text}')
    return response.json()

def post(endpoint, json=None):
    response = requests.post(f'{BASE_URL}{endpoint}', json=json)
    if response.status_code != 200:
        raise GeorefClientException(f'Error {response.status_code}: {response.text}')
    return response.json()

class GeorefClientException(Exception):
    pass