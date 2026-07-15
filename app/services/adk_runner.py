from app.services.context_service import reset_context
from dotenv import load_dotenv

load_dotenv()

import os

from app.config.settings import settings

os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"
os.environ["GOOGLE_CLOUD_PROJECT"] = settings.PROJECT_ID
os.environ["GOOGLE_CLOUD_LOCATION"] = settings.LOCATION

import asyncio
import uuid

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

from app.adk.root_agent import root_agent
from app.core.logging import get_logger

logger = get_logger(__name__)

APP_NAME = "civicsphere_ai"

# Create an in-memory session service
session_service = InMemorySessionService()

reset_context()

# Initialize the ADK Runner
runner = Runner(
    agent=root_agent,
    app_name=APP_NAME,
    session_service=session_service,
)


async def run_agent(query: str) -> str:
    """
    Executes the root ADK agent with the user's query and
    returns the final response.
    """

    user_id = "demo_user"
    session_id = str(uuid.uuid4())

    logger.info("Creating ADK session")

    # Create a new session
    await session_service.create_session(
        app_name=APP_NAME,
        user_id=user_id,
        session_id=session_id,
    )

    # Build the user message
    message = Content(
        role="user",
        parts=[
            Part(text=query)
        ],
    )

    final_response = ""

    logger.info("Executing Root Agent")

    # Execute the agent
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=message,
    ):
        if (
            event.is_final_response()
            and event.content
            and event.content.parts
        ):
            final_response = event.content.parts[0].text

    logger.info("Response generated successfully")

    return final_response


def run(query: str) -> str:
    """
    Synchronous wrapper around the async ADK runner.
    Useful for FastAPI endpoints.
    """
    return asyncio.run(run_agent(query))