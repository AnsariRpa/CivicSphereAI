from app.adk.root_agent import root_agent


class ADKService:
    """
    Wrapper around the CivicSphere Root Agent.
    This will later manage sessions, memory, and multi-agent orchestration.
    """

    def __init__(self):
        self.agent = root_agent

    def get_agent(self):
        return self.agent