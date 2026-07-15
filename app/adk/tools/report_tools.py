from app.adk.constants import WASTE_TABLE
from app.adk.tools.bigquery_tool import BigQueryTool


def get_ward_report(ward_name: str) -> dict:
    """
    Retrieve civic data for a specific ward.
    """

    tool = BigQueryTool()

    sql = f"""
    SELECT
        ward_name,
        waste_collected_tons,
        complaints,
        recycling_rate
    FROM
        `{WASTE_TABLE}`
    WHERE
        LOWER(ward_name) = LOWER('{ward_name}')
    LIMIT 1
    """

    rows = tool.execute(sql)

    return rows[0] if rows else {}