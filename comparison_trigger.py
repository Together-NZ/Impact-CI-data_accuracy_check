from comparison_bigquery import ExecuteCommand
from comparison_source import Comparison

class ComparisonTrigger:
    def __init__(self,project_name:str,destination_table:str,table_name:str,source_name:str,start_date:str,end_date:str):
        self.project_name = project_name
        self.destination_table = destination_table
        self.table_name = table_name
        self.source_name = source_name
        self.start_date = start_date
        self.end_date = end_date
        