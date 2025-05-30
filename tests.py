from pygeorefar.GeorefClient import GeorefClientV1
from pygeorefar.v1.models.provincia import Provincia

grc = GeorefClientV1()

provincias = grc.get_provincias()

for provincia in provincias:
    print(provincia)