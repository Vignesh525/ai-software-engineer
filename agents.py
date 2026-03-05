from crewai import Agent
from llm_config import llm
from tools import web_search

product_manager = Agent(
    role="Product Manager",
    goal="Translate user ideas into clear software requirements",
    backstory="Experienced product manager specializing in AI products.",
    tools=[web_search],
    llm=llm,
    verbose=True
)

architect = Agent(
    role="Software Architect",
    goal="Design scalable software architecture",
    backstory="Expert in backend systems and clean architecture.",
    llm=llm,
    verbose=True
)

developer = Agent(
    role="Python Developer",
    goal="Write production ready Python code",
    backstory="Senior backend engineer skilled in APIs and databases.",
    llm=llm,
    verbose=True
)

qa_engineer = Agent(
    role="QA Engineer",
    goal="Write automated tests to ensure code quality",
    backstory="Expert in automated testing and bug detection.",
    llm=llm,
    verbose=True
)

reviewer = Agent(
    role="Code Reviewer",
    goal="Improve code quality and best practices",
    backstory="Senior engineer responsible for reviewing production code.",
    llm=llm,
    verbose=True
)