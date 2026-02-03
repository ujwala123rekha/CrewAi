from crewai import Agent
from llm.model import get_model

def create_teacher():
    return Agent(
        role="Teacher",
        goal="Explain clearly",
        backstory="Good AI teacher",
        llm=get_model(),
        verbose=True
    )
