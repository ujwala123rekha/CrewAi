from crewai import LLM

def get_model():
 return LLM(
    model = "ollama/phi",
    base_url="http://localhost:11434"
)