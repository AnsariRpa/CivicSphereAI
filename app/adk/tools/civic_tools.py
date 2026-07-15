from app.adk.tools.bigquery_tool import BigQueryTool


def get_waste_collection_summary():
    """
    Retrieve the waste collection summary.
    """

    tool = BigQueryTool()

    return tool.get_waste_summary()