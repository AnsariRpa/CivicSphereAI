from google.cloud import bigquery

from app.adk.constants import WASTE_TABLE
from app.adk.tools.base_tool import BaseTool


class BigQueryTool(BaseTool):

    def __init__(self):
        self.client = bigquery.Client()

    def execute(self, sql: str):
        query_job = self.client.query(sql)
        return [dict(row) for row in query_job.result()]

    def get_waste_summary(self):

        sql = f"""
        SELECT
            ward_name,
            waste_collected_tons,
            complaints,
            recycling_rate
        FROM
            `{WASTE_TABLE}`
        ORDER BY waste_collected_tons DESC
        """

        return self.execute(sql)