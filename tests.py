import pytest
from src.client import GeorefClient
from src.models import Provincia, Departamento, Municipio

@pytest.fixture
def client():
    return GeorefClient()

# Tests GET
def test_get_provincias(client):
    provincias = client.get_provincias(max=5)
    
    assert len(provincias) <= 5
    assert all(isinstance(p, Provincia) for p in provincias)
    assert all(hasattr(p, 'id') and hasattr(p, 'nombre') for p in provincias)

def test_get_provincias_con_filtro(client):
    provincias = client.get_provincias(nombre='Buenos Aires', exacto=True)
    
    assert len(provincias) == 1
    assert provincias[0].nombre == 'Buenos Aires'

def test_get_departamentos_por_provincia(client):
    departamentos = client.get_departamentos(provincia='06', max=3)
    
    assert len(departamentos) <= 3
    assert all(isinstance(d, Departamento) for d in departamentos)
    assert all(d.provincia.id == '06' for d in departamentos if d.provincia)

# Tests POST
def test_post_provincias(client):
    queries = [
        {'nombre': 'Buenos Aires'},
        {'nombre': 'Córdoba'},
    ]
    
    resultados = client.post_provincias(queries)
    
    assert len(resultados) == 2
    assert all(isinstance(r, list) for r in resultados)
    assert all(isinstance(p, Provincia) for r in resultados for p in r)

def test_post_municipios_multiples_consultas(client):
    queries = [
        {'provincia': '06', 'max': 2},
        {'nombre': 'La Plata', 'exacto': True},
    ]
    
    resultados = client.post_municipios(queries)
    
    assert len(resultados) == 2
    assert len(resultados[0]) <= 2
    assert all(isinstance(m, Municipio) for r in resultados for m in r)

def test_parametros_invalidos(client):
    with pytest.raises(ValueError, match="Parámetros inválidos"):
        client.get_provincias(campo_inexistente='valor')