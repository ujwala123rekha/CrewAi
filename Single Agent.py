from crewai import Crew,Agent,LLM,Task

llm =LLM(
    model = "ollama/phi",
    base_url="http://localhost:11434"
)

researcher = Agent(
    role="AI research Agent",
    goal="Explain everything easily and clearly",
    backstory="You are an helpful AI assistant",
    llm =llm,
    verbose=True
)

task = Task(
       description= "Explain about Agentic AI",
       agent=researcher,
    expected_output="A clear indepth explanation with examples"
)

crew = Crew(
    agents=[researcher],
    tasks=[task],
    verbose=True
)

result = crew.kickoff()
print(result) 