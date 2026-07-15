from app.adk.tools.bigquery_tool import BigQueryTool


def get_highest_complaint_ward() -> dict:
    """
    Return the ward with the highest complaint count.
    """

    tool = BigQueryTool()

    rows = tool.execute(
        """
        SELECT
            ward_name,
            complaints,
            recycling_rate,
            waste_collected_tons
        FROM
            `apac2cl.civicsphere_ai.waste_collection`
        ORDER BY complaints DESC
        LIMIT 1
        """
    )

    return rows[0] if rows else {}