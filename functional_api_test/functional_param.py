import json

class FunctionalParam:
    @staticmethod
    def get_base_endpoint():
        with (open("/Users/jyotil/api_python_pytest_proj/config/endpoints.json") as json_file):
            properties = json.load(json_file)
            env = properties["environment"]["env"]
            return properties[env]["base_url"]
