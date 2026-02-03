from crewai import Agent
from llm.model import get_model

def create_researcher():
    return Agent(
        role="Researcher",
        goal="Collect accurate information",
        backstory="Expert AI researcher",
        llm=get_model(),
        verbose=True
    )