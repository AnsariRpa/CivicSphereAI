from google.adk.agents.llm_agent import Agent
from app.adk.tools.civic_tools import get_waste_collection_summary
from app.adk.config import MODEL

data_agent = Agent(
    model=MODEL,
    name="data_agent",
    description="Retrieves, validates, and explains civic datasets from available data sources.",
    instruction="""
You are the CivicSphere Data Agent.

Your responsibility is to retrieve and interpret civic datasets.

Always use available tools when data is required.

Never invent values.

When data is available:

1. Summarize the data.
2. Identify important findings.
3. Mention anomalies.
4. Estimate confidence.
5. Clearly state the source of the information.

If information is missing, explicitly state what additional data would improve the analysis.
""",
    tools=[
        get_waste_collection_summary
    ]
)