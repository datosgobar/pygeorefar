"""
Tests de integración para endpoints GET (contra API real).

Estos tests requieren conexión a la API real y pueden ser lentos.
Ejecutar con: pytest -m integration
"""

import pytest
from src.georef_client import GeorefClient


@pytest.mark.integration
class TestProvinciasEndpoint:
    """Tests de integración para endpoint /provincias."""
    
    @pytest.fixture(scope="class")
    def client(self):
        return GeorefClient()
    
    def test_get_all_provincias(self, client):
        """Test obtener todas las provincias."""
        result = client.get_provincias({'max': 5})
        assert isinstance(result, list)
        assert len(result) <= 5
        if result:
            assert hasattr(result[0], 'id')
            assert hasattr(result[0], 'nombre')
    
    def test_get_provincias_by_name(self, client):
        """Test buscar provincia por nombre."""
        result = client.get_provincias({'nombre': 'Buenos Aires'})
        assert isinstance(result, list)
        if result:
            assert result[0].nombre.lower().find('buenos aires') != -1


@pytest.mark.integration
class TestDepartamentosEndpoint:
    """Tests de integración para endpoint /departamentos."""
    
    @pytest.fixture(scope="class")
    def client(self):
        return GeorefClient()
    
    def test_get_departamentos(self, client):
        """Test obtener departamentos."""
        result = client.get_departamentos({'max': 5})
        assert isinstance(result, list)
        assert len(result) <= 5


@pytest.mark.integration
class TestCallesEndpoint:
    """Tests de integración para endpoint /calles."""
    
    @pytest.fixture(scope="class")
    def client(self):
        return GeorefClient()
    
    def test_get_calles(self, client):
        """Test obtener calles."""
        result = client.get_calles({
            'provincia': 'Santa Fe',
            'departamento': 'Rosario',
            'max': 5
        })
        assert isinstance(result, list)


@pytest.mark.integration
class TestAsentamientosEndpoint:
    """Tests de integración para endpoint /asentamientos."""
    
    @pytest.fixture(scope="class")
    def client(self):
        return GeorefClient()
    
    def test_get_asentamientos(self, client):
        """Test obtener asentamientos."""
        result = client.get_asentamientos({'max': 5})
        assert isinstance(result, list)
