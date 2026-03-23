import json
from google.cloud import secretmanager
from google.cloud import bigquery
import requests
class Comparison_source:
    def __init__(self,comparison_name:str,dimension_filter:str,comparison_start_date:str,comparison_end_date:str,
                 secret_name:str,project_id:str):
        self.comparison_name = comparison_name
        self.dimension_filter = dimension_filter
        self.comparison_start_date = comparison_start_date
        self.comparison_end_date = comparison_end_date
        self.secret_name = secret_name
        self.project_id = project_id
    def _read_common_secrets(self):
        client = secretmanager.SecretManagerServiceClient()
        secret_path="projects/739679429225/secrets/airflow-variables-meltano_common_secret/versions/latest"
        response = client.access_secret_version(name=secret_path)
        return json.loads(response.payload.data.decode("UTF-8"))
    def read_secrets(self):
        common_secrets = self._read_common_secrets()
        client_secrets = json.loads(
            secretmanager.SecretManagerServiceClient()
            .access_secret_version(name=f"projects/{self.project_id}/secrets/{self.secret_name}/versions/latest")
            .payload.data.decode("UTF-8")
        )
        return {**common_secrets, **client_secrets}
    
    def get_comparison_name(self):
        return self.comparison_name

    def get_dimension_filter(self):
        return self.dimension_filter

    def get_comparison_start_date(self):
        return self.comparison_start_date

    def get_comparison_end_date(self):
        return self.comparison_end_date
    
    def get_comparison_api(self):
        secrets = self.read_secrets()
        meta_account_id = secrets["TAP_FACEBOOK_AIRBYTE_CONFIG_ACCOUNT_ID"]
        comparison_api = {
            "meta":f"https://graph.facebook.com/v25.0/act_{meta_account_id}/insights"
        }
        return comparison_api[self.comparison_name]
    def get_comparison_params(self):
        secrets = self.read_secrets()
        access_token = secrets["TAP_FACEBOOK_AIRBYTE_CONFIG_ACCESS_TOKEN"]
        comparison_params = {
            "meta":{
                "fields":"spend,impressions,clicks",
                "time_range":json.dumps({"since":self.comparison_start_date,"until":self.comparison_end_date}),
                "access_token":f"{access_token}"
            }
        }
        return comparison_params[self.comparison_name]
    def get_comparison_data(self):
        api = self.get_comparison_api()
        params = self.get_comparison_params()
        response = requests.get(api, params=params)
        media_cost = response.json()["data"][0]["spend"]
        impression = response.json()["data"][0]["impressions"]
        click = response.json()["data"][0]["clicks"]
        return media_cost,impression,click
    
    

    
    #projects/739679429225/secrets/airflow-variables-meltano_amp_main