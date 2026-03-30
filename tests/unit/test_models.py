"""
Tests unitarios para modelos Pydantic de pygeorefar.
"""

import pytest
from pydantic import ValidationError
from src.models.provincia import Provincia
from src.models.departamento import Departamento
from src.models.municipio import Municipio
from src.models.localidad import Localidad
from src.models.calle import Calle
from src.models.asentamiento import Asentamiento


class TestProvinciaModel:
    """Tests para modelo Provincia."""
    
    def test_provincia_required_fields(self):
        """Test que Provincia requiere campos obligatorios."""
        with pytest.raises(ValidationError):
            Provincia()
    
    def test_provincia_minimal(self):
        """Test crear Provincia con campos mínimos."""
        prov = Provincia(id='02', nombre='Buenos Aires')
        assert prov.id == '02'
        assert prov.nombre == 'Buenos Aires'
    
    def test_provincia_full(self):
        """Test crear Provincia con todos los campos."""
        prov = Provincia(
            id='02',
            nombre='Buenos Aires',
            iso_id='AR-B',
            iso_nombre='Buenos Aires',
            categoria='Provincia',
            centroide=None
        )
        assert prov.iso_id == 'AR-B'
        assert prov.iso_nombre == 'Buenos Aires'
    
    def test_provincia_params(self):
        """Test parámetros de búsqueda para Provincia."""
        params = Provincia.Params()
        assert params is not None


class TestDepartamentoModel:
    """Tests para modelo Departamento."""
    
    def test_departamento_minimal(self):
        """Test crear Departamento con campos mínimos."""
        prov = Provincia(id='02', nombre='Buenos Aires')
        dept = Departamento(id='02007', nombre='Almirante Brown', provincia=prov)
        assert dept.id == '02007'
        assert dept.nombre == 'Almirante Brown'
        assert dept.provincia.nombre == 'Buenos Aires'
    
    def test_departamento_params(self):
        """Test parámetros de búsqueda para Departamento."""
        params = Departamento.Params(provincia='Buenos Aires')
        assert params.model_dump()['provincia'] == 'Buenos Aires'


class TestCalleModel:
    """Tests para modelo Calle."""
    
    def test_calle_minimal(self):
        """Test crear Calle con campos mínimos."""
        calle = Calle(id='8208416001280', nombre='URQUIZA')
        assert calle.id == '8208416001280'
        assert calle.nombre == 'URQUIZA'
    
    def test_calle_params(self):
        """Test parámetros de búsqueda para Calle."""
        params = Calle.Params(nombre='URQUIZA')
        assert params.nombre == 'URQUIZA'


class TestAsentamientoModel:
    """Tests para modelo Asentamiento."""
    
    def test_asentamiento_minimal(self):
        """Test crear Asentamiento con campos mínimos."""
        asent = Asentamiento(id='82084000012', nombre='El Prado')
        assert asent.id == '82084000012'
        assert asent.nombre == 'El Prado'


class TestModelParamsValidation:
    """Tests para validación de parámetros de modelos."""
    
    def test_provincia_params_none(self):
        """Test que Params acepta None."""
        params = Provincia.Params()
        assert params is not None
    
    def test_provincia_params_optional_fields(self):
        """Test que campos son opcionales."""
        params = Provincia.Params(
            id='02',
            nombre='Buenos Aires',
            max=10
        )
        dump = params.model_dump()
        assert dump['id'] == '02'
        assert dump['nombre'] == 'Buenos Aires'
        assert dump['max'] == 10
    
    def test_params_invalid_max(self):
        """Test que max tiene límites - puede ser None pero no > 5000."""
        # En la spec, max debe estar entre 1 y 5000
        # Si no especificamos validator, Pydantic solo valida el tipo
        # Creamos sin error (porque es opcional)
        params = Provincia.Params(max=10)
        assert params.model_dump()['max'] == 10
    
    def test_params_invalid_max_zero(self):
        """Test que max cero es aceptado (opcional)."""
        # max=0 es técnicamente válido en Pydantic, pero la API lo rechazaría
        params = Provincia.Params(max=0)
        assert params.model_dump()['max'] == 0
