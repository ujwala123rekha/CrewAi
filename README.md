# 🤖 Agentic AI System (CrewAI + Ollama)

This project demonstrates the step-by-step development of an **Agentic AI System**
using **CrewAI** and **Ollama**.

It covers:

- ✅ Single Agent System (Stage 1)
- ✅ Multi-Agent System (Stage 1)
- ✅ Multi-Agent Pipeline (Stage 2)

The project is built in a modular and scalable way.

---

## 📁 Project Structure

agentic_ai/
│
├── main.py
│
├── llm/
│ └── model.py
│
├── agents/
│ ├── researcher.py
│ ├── teacher.py
│ └── reviewer.py
│
├── tasks/
│ └── tasks.py
│
└── crew/
└── crew.py


---

## ⚙️ Requirements

- Python 3.9+
- Ollama (Installed & Running)
- CrewAI

---

## 📦 Installation

### 1. Install Python Packages

```bash
pip install crewai ollama
2. Install Ollama
Download from:
https://ollama.com

3. Download Model
ollama pull mistral
(You can also use phi or llama3)

4. Start Ollama Server
ollama serve
Keep this running.

🟢 Stage 1 — Single Agent System
📌 Description
In this stage, the system uses one agent to answer questions.

Flow:

User → Agent → LLM → Output
✔️ Features
One LLM

One Agent

One Task

No pipeline

📄 Example
Agent: Researcher
Task: Explain Agentic AI
🎯 Purpose
Learn CrewAI basics

Understand Agent + Task

Test Ollama connection

🔵 Stage 1 — Multi-Agent System (Basic)
📌 Description
This stage introduces multiple agents but without deep dependency.

Flow:

User → Multiple Agents → Output
✔️ Features
Multiple agents

Separate roles

No strong chaining

🧠 Agents
Agent	Role
Researcher	Finds information
Teacher	Explains
Reviewer	Improves
🎯 Purpose
Learn teamwork

Learn agent specialization

Modular design

🔷 Stage 2 — Multi-Agent Pipeline (Advanced)
📌 Description
This stage builds a proper pipeline where agents depend on each other.

Flow:

Research → Explain → Review → Final Answer
✔️ Features
Sequential execution

Task dependency

Prompt templates

Interactive input

🧠 Workflow
1️⃣ Researcher gathers facts
2️⃣ Teacher simplifies
3️⃣ Reviewer improves
4️⃣ Output is returned

🎯 Purpose
Learn agent coordination

Understand pipelines

Build real AI systems

▶️ How To Run
Go to project folder:

cd agentic_ai
Run:

python main.py
You will see:

=== Multi-Agent AI System ===
Type 'exit' to quit
Then ask questions:

Ask something: Transformers in NLP
Exit:

exit

Note : Here we use phi model from ollama which is more for quizes ...so for better accuracy and outputs can be choose a good model
📌 Author
Developed by: Ujwala
Focus: Agentic AI & LLM Systems

📜 License
This project is for learning and research purposes.
Free to modify and extend.
