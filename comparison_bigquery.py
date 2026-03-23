
from google.cloud import secretmanager
import json
import requests
from google.cloud import bigquery

client = bigquery.Client()

class Comparison_bigquery:
    def __init__(self,project_name:str,destination_table:str,table_name:str,source_name:str,start_date:str,end_date:str):
        self.project_name = project_name
        self.destination_table = destination_table
        self.table_name = table_name
        self.start_date = start_date
        self.end_date = end_date


    def execute_command(self):
        client = bigquery.Client(project=self.project_name)
        query = f"""
            SELECT SUM(media_cost) as media_cost, SUM(impressions) as impressions, SUM(clicks) as clicks
            FROM `{self.project_name}.{self.destination_table}.{self.table_name}`
            WHERE date BETWEEN '{self.start_date}' AND '{self.end_date}'
        """
        result = client.query(query).result()
        row = list(result)[0]
        return row.media_cost, row.impressions, row.clicks



