from crewai import Agent
from llm.model import get_model

def create_reviewer():
    return Agent(
        role="Reviewer",
        goal="Improve quality",
        backstory="Strict reviewer",
        llm=get_model(),
        verbose=True
    )
