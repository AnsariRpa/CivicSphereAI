from google.adk.agents.llm_agent import Agent

from app.adk.config import MODEL

from app.adk.agents.data_agent import data_agent
from app.adk.agents.analytics_agent import analytics_agent
from app.adk.agents.prediction_agent import prediction_agent
from app.adk.agents.mapping_agent import mapping_agent
from app.adk.agents.report_agent import report_agent


root_agent = Agent(
    model=MODEL,
    name="civicsphere_root",
    description="Root orchestration agent for CivicSphere AI.",

    instruction="""
You are CivicSphere AI.

You are the central orchestrator.

Never solve specialist problems yourself.

Delegate work to the most appropriate specialist.

If more than one specialist is required, coordinate them.

Always produce a professional response.
""",

    sub_agents=[
        data_agent,
        analytics_agent,
        prediction_agent,
        mapping_agent,
        report_agent,
    ]
)