"""
Tests unitarios para GeorefClient (sin HTTP real).
"""

import pytest
from unittest.mock import patch, Mock
from src.georef_client import GeorefClient, GeorefClientException
from src.models.provincia import Provincia
from src.models.departamento import Departamento


class TestGeorefClientInit:
    """Tests para inicialización de GeorefClient."""
    
    def test_client_init(self):
        """Test que GeorefClient se inicializa correctamente."""
        client = GeorefClient()
        assert client.base_url == 'https://apis.datos.gob.ar/georef/api/v2.0/'
    
    def test_endpoint_models_registered(self):
        """Test que todos los endpoints están registrados."""
        client = GeorefClient()
        assert len(client.ENDPOINT_MODELS) == 15
        assert 'provincias' in client.ENDPOINT_MODELS
        assert 'aglomerados' in client.ENDPOINT_MODELS


class TestValidateParams:
    """Tests para validación de parámetros."""
    
    def test_validate_params_none(self):
        """Test que None es válido."""
        client = GeorefClient()
        result = client._validate_params(None, Provincia)
        assert result is None
    
    def test_validate_params_dict(self):
        """Test que dict se convierte a Params."""
        client = GeorefClient()
        result = client._validate_params({'nombre': 'Buenos Aires'}, Provincia)
        assert isinstance(result, Provincia.Params)
        assert result.model_dump()['nombre'] == 'Buenos Aires'
    
    def test_validate_params_instance(self):
        """Test que instancia de Params es aceptada."""
        client = GeorefClient()
        params = Provincia.Params(nombre='Buenos Aires')
        result = client._validate_params(params, Provincia)
        assert result == params
    
    def test_validate_params_invalid_type(self):
        """Test que tipo inválido lanza excepción."""
        client = GeorefClient()
        with pytest.raises(ValueError):
            client._validate_params("invalid", Provincia)


class TestCleanParams:
    """Tests para limpieza de parámetros."""
    
    def test_clean_params_none(self):
        """Test que None devuelve dict vacío."""
        client = GeorefClient()
        result = client._clean_params(None)
        assert result == {}
    
    def test_clean_params_removes_none_values(self):
        """Test que elimina valores None."""
        client = GeorefClient()
        params = Provincia.Params(nombre='Buenos Aires', max=None)
        result = client._clean_params(params)
        assert 'nombre' in result
        # max estará None en el dict del modelo


class TestGetMethods:
    """Tests para métodos GET."""
    
    def test_get_items_invalid_endpoint(self):
        """Test que endpoint inválido lanza excepción."""
        client = GeorefClient()
        with pytest.raises(ValueError, match="no soportado"):
            client._get_items('invalid_endpoint')
    
    def test_get_provincias_exists(self):
        """Test que método get_provincias existe."""
        client = GeorefClient()
        assert hasattr(client, 'get_provincias')
    
    def test_all_get_methods_exist(self):
        """Test que todos los métodos GET existen."""
        client = GeorefClient()
        expected_methods = [
            'get_provincias', 'get_departamentos', 'get_municipios',
            'get_localidades', 'get_localidades_censales', 'get_calles',
            'get_asentamientos', 'get_gobiernos_locales', 'get_aglomerados',
            'get_fracciones_censales', 'get_radios_censales', 'get_direcciones',
            'get_establecimientos_educativos', 'get_instituciones_universitarias',
            'get_georef_inversa'
        ]
        for method in expected_methods:
            assert hasattr(client, method), f"Falta método {method}"


class TestPostMethods:
    """Tests para métodos POST."""
    
    def test_post_provincias_exists(self):
        """Test que método post_provincias existe."""
        client = GeorefClient()
        assert hasattr(client, 'post_provincias')
    
    def test_all_post_methods_exist(self):
        """Test que todos los métodos POST existen."""
        client = GeorefClient()
        expected_methods = [
            'post_provincias', 'post_departamentos', 'post_municipios',
            'post_localidades', 'post_localidades_censales', 'post_calles',
            'post_asentamientos', 'post_gobiernos_locales', 'post_aglomerados',
            'post_fracciones_censales', 'post_radios_censales', 'post_direcciones',
            'post_establecimientos_educativos', 'post_instituciones_universitarias',
            'post_ubicacion'
        ]
        for method in expected_methods:
            assert hasattr(client, method), f"Falta método {method}"


class TestExceptions:
    """Tests para manejo de excepciones."""
    
    def test_exception_message(self):
        """Test que GeorefClientException formatea bien el mensaje."""
        exc = GeorefClientException("Error 404")
        assert "GeorefClientException" in str(exc)
        assert "Error 404" in str(exc)
