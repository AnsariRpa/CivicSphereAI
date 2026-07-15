from abc import ABC, abstractmethod


class BaseTool(ABC):
    """
    Base class for all CivicSphere tools.
    """

    @abstractmethod
    def execute(self, *args, **kwargs):
        """Execute the tool."""
        raise NotImplementedError