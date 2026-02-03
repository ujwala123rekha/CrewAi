from crewai import Crew, Process


# -------------------------------
# Create Crew Function
# -------------------------------

def create_crew(agents, tasks):

    return Crew(
        agents=agents,
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )

