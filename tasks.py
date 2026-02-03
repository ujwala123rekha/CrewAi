from crewai import Task


RESEARCH_TEMPLATE = """
Research the topic below using verified facts.
Do not guess.
- Do NOT create questions
- Do NOT analyze statements
- Do NOT invent tasks
- Stay on topic
just research about task

Topic: {topic}

Provide:
- Background
- Key facts
- Important points
"""

EXPLAIN_TEMPLATE = """
Using the research above,
explain the topic simply.

Topic: {topic}
"""

REVIEW_TEMPLATE = """
Review and improve the explanation.
Fix mistakes and improve clarity.
"""


def create_tasks(topic, researcher, teacher, reviewer):

    task1 = Task(
        description=RESEARCH_TEMPLATE.format(topic=topic),
        agent=researcher,
        expected_output="Factual research notes"
    )

    task2 = Task(
        description=EXPLAIN_TEMPLATE.format(topic=topic),
        agent=teacher,
        expected_output="Simple explanation"
    )

    task3 = Task(
        description=REVIEW_TEMPLATE,
        agent=reviewer,
        expected_output="Polished answer"
    )

    return [task1, task2, task3]
