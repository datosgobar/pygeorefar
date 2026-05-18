# pygeorefar - Cliente Python para API Georef Argentina V2

Cliente Python completo para la **API del Servicio de Normalización de Datos Geográficos de Argentina** (Georef V2).

Permite acceso programático a información de unidades territoriales (provincias, departamentos, municipios, localidades, calles, asentamientos, entre otros) y servicios de georreferencia.

## Características

- ✅ **15 endpoints GET** - Búsquedas simples en todas las entidades geográficas
- ✅ **15 endpoints POST** - Búsquedas en lote para procesamiento masivo
- ✅ **Georreferencia inversa** - Encontrar ubicación desde coordenadas (lat/lon)
- ✅ **Validación de parámetros** - Con Pydantic para máxima seguridad
- ✅ **Modelos de datos** - Tipado fuerte con Python 3.7+
- ✅ **Documentación** - Docstrings y ejemplos en cada método

## Instalación

### Requerimientos

- Python 3.7+
- pip

### Desde PyPI (próximamente)

```bash
pip install pygeorefar
```

### Desde fuente

```bash
git clone https://github.com/usuario/pygeorefar.git
cd pygeorefar
pip install -e .
```

## Uso Rápido

### Búsqueda simple de provincias

```python
from src.georef_client import GeorefClient

client = GeorefClient()

# Obtener todas las provincias
provincias = client.get_provincias({'max': 10})
for prov in provincias:
    print(f"{prov.id}: {prov.nombre}")
```

### Búsqueda por nombre

```python
# Buscar provincia específica
buenos_aires = client.get_provincias({'nombre': 'Buenos Aires'})
print(buenos_aires[0].nombre)  # "Buenos Aires"
```

### Buscar departamentos de una provincia

```python
departamentos = client.get_departamentos({
    'provincia': 'Santa Fe',
    'max': 5
})
for dept in departamentos:
    print(f"{dept.nombre} - {dept.provincia.nombre}")
```

### Georreferencia inversa (encontrar ubicación desde coordenadas)

```python
# Obtener información from lat/lon
ubicacion = client.get_georef_inversa({
    'lat': -32.88,
    'lon': -60.70
})
print(f"Provincia: {ubicacion[0].provincia.nombre}")
print(f"Departamento: {ubicacion[0].departamento.nombre}")
```

### Búsquedas en lote (POST)

```python
# Procesar múltiples búsquedas simultaneamente
provincias_bulk = client.post_provincias([
    {'nombre': 'Buenos Aires'},
    {'nombre': 'Santa Fe'},
    {'nombre': 'Córdoba'}
])

for i, resultado in enumerate(provincias_bulk):
    print(f"Búsqueda {i+1}: {len(resultado)} resultados")
```

### Normalización de direcciones

```python
# Normalizar una dirección
direcciones = client.get_direcciones({
    'direccion': 'Av. Rivadavia 1000',
    'provincia': 'Buenos Aires'
})

if direcciones:
    dir_normalizada = direcciones[0]
    print(f"Nomenclatura: {dir_normalizada.nomenclatura}")
    print(f"Ubicación: {dir_normalizada.ubicacion}")
```

## Endpoints disponibles

### Entidades territoriales

- **Provincias** - `get_provincias()`, `post_provincias()`
- **Departamentos** - `get_departamentos()`, `post_departamentos()`
- **Municipios** - `get_municipios()`, `post_municipios()`
- **Gobiernos locales** - `get_gobiernos_locales()`, `post_gobiernos_locales()`
- **Localidades** - `get_localidades()`, `post_localidades()`
- **Localidades censales** - `get_localidades_censales()`, `post_localidades_censales()`
- **Asentamientos** - `get_asentamientos()`, `post_asentamientos()`
- **Aglomerados** - `get_aglomerados()`, `post_aglomerados()`
- **Fracciones censales** - `get_fracciones_censales()`, `post_fracciones_censales()`
- **Radios censales** - `get_radios_censales()`, `post_radios_censales()`

### Servicios especiales

- **Calles** - `get_calles()`, `post_calles()`
- **Direcciones** - `get_direcciones()`, `post_direcciones()` (normalización)
- **Ubicación** - `get_georef_inversa()`, `post_ubicacion()` (georreferencia inversa)
- **Educación** - `get_establecimientos_educativos()`, `post_establecimientos_educativos()`
- **Universidades** - `get_instituciones_universitarias()`, `post_instituciones_universitarias()`

## Parámetros comunes

Todos los endpoints GET aceptan:

| Parámetro | Tipo | Descrip ción |
|-----------|------|-------------|
| `id` | str | Filtrar por ID (soporta múltiples IDs separados por coma) |
| `nombre` | str | Filtrar por nombre |
| `max` | int | Máximo de resultados (default: 10, máx: 5000) |
| `inicio` | int | Inicio de paginación (default: 0) |
| `exacto` | bool | Búsqueda exacta cuando está presente |
| `orden` | str | Campo para ordenar: `id` o `nombre` |
| `campos` | str | Campos a incluir: `basico`, `estandar`, `completo` |
| `aplanar` | bool | Aplanar respuesta JSON cuando está presente |
| `formato` | str | Formato de respuesta: `json`, `geojson`, `csv`, `xml` |

## Ejemplos avanzados

### Paginación

```python
# Obtener provincias de 10 en 10
for inicio in range(0, 24, 10):
    provincias = client.get_provincias({
        'inicio': inicio,
        'max': 10
    })
    print(f"Batch de {inicio}: {len(provincias)} items")
```

### Validación con Pydantic

```python
from src.models.provincia import Provincia

# Los parámetros se validan automáticamente
try:
    prov = client.get_provincias({'max': 'invalido'})  # Lanzará excepción
except Exception as e:
    print(f"Error de validación: {e}")
```

### Búsquedas condicionales

```python
# Buscar départamentos en Rosario
departamentos = client.get_departamentos({
    'provincia': 'Santa Fe',
    'nombre': 'Rosario',
    'exacto': True
})
```

## Tests

Ejecutar tests unitarios:

```bash
pytest tests/unit -v
```

Ejecutar tests de integración (requiere API accesible):

```bash
pytest tests/integration -v -m integration
```

Cobertura de tests:

```bash
pytest --cov=src tests/
```

## Documentación oficial

- [Documentación de Georef](https://apis.datos.gob.ar/georef)
- [GitHub del proyecto](https://github.com/datosgobar/georef-ar-api)
- [Especificación OpenAPI](https://raw.githubusercontent.com/datosgobar/georef-ar-api/development/docs/open-api/spec/openapi.json)

## Licencia

Este proyecto está bajo licencia MIT. Ver [LICENSE](LICENSE) para detalles.

## Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Estado del proyecto

- ✅ Fase 1: 10 bugs críticos corregidos (herencia de modelos, URLs, serialización, validación, packaging)
- ✅ Fase 2: 15 endpoints GET implementados
- ✅ Fase 3: 15 endpoints POST implementados
- ✅ Fase 4: Tests unitarios (59 tests, 100% pass)
- ✅ Fase 5: Documentación y packaging

### Próximas mejoras

- [ ] Tests de integración contra API real
- [ ] Soporte para streaming de resultados grandes
- [ ] Caché local de resultados
- [ ] Rate limiting automático
- [ ] Retry automático con backoff
- [ ] Distribución en PyPI
- [ ] Docs Sphinx
- [ ] Type hints más estrictos (mypy)
