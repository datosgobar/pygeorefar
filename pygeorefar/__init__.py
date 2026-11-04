"""pygeorefar - Cliente Python para la API Georef Argentina (v2)"""

from .georef_client import GeorefClient, GeorefClientException

__version__ = "0.1.0"
__all__ = ["GeorefClient", "GeorefClientException"]
