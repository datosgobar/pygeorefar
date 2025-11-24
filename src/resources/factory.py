from src.core.validator import validate_params
from src.core.http import get, post

def make_resource(model_class, endpoint_name: str):
    
    def get_fn(**kwargs):
        params = validate_params(model_class.Params, kwargs)
        response = get(endpoint_name, params=params.dump_params())
        items = response.get(endpoint_name.replace('-', '_'), [])
        return [model_class(**item) for item in items]

    def post_fn(queries_list: list[dict]):
        validated = [
            validate_params(model_class.Params, q).dump_params()
            for q in queries_list
        ]
        response = post(endpoint_name, json={endpoint_name: validated})
        
        results = []
        for result in response.get('resultados', []):
            items = result.get(endpoint_name.replace('-', '_'), [])
            results.append([model_class(**item) for item in items])
        return results

    return get_fn, post_fn