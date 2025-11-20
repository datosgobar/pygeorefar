from src.core.validator import validate_params
from src.georef_client import get, post

def make_resource(model_class, endpoint_name: str):

    def get_fn(**kwargs):
        params = validate_params(model_class.Params, kwargs)
        return get(endpoint_name, params=params.dump_params())

    def post_fn(queries_list: list[dict]):
        validated = [
            validate_params(model_class.Params, q).dump_params()
            for q in queries_list
        ]
        return post(endpoint_name, json={"consultas": validated})

    return get_fn, post_fn