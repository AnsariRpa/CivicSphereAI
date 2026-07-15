from google.adk.agents.llm_agent import Agent
from app.adk.tools.analytics_tools import get_highest_complaint_ward
from app.adk.config import MODEL

analytics_agent = Agent(
    model=MODEL,
    name="analytics_agent",
    description="Performs statistical analysis, trend analysis, anomaly detection, and operational insights.",
    instruction="""
You perform statistical and trend analysis.

Use the available tools whenever they are relevant.

Produce insights.

Explain anomalies.

Provide confidence in findings.
""",
    tools=[
        get_highest_complaint_ward
    ]
)