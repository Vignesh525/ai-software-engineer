from crewai import Task
from agents import product_manager, architect, developer, qa_engineer, reviewer


def requirement_task(idea):
    return Task(
        description=f"""
Analyze the following project idea and write detailed software requirements.

IDEA:
{idea}

Include:
features
API endpoints
database requirements
""",
        expected_output="A structured requirements document with features, API endpoints, and database requirements.",
        agent=product_manager,
    )


def design_task():
    return Task(
        description="""
Design the system architecture.

Include:
project structure
modules
database schema
API design
""",
        expected_output="A system design document covering architecture, modules, schema, and API design.",
        agent=architect,
    )


def coding_task():
    return Task(
        description="""
Write the Python implementation for the system.

Include:
main application
API routes
database models
requirements.txt
""",
        expected_output="Production-ready Python code skeleton with API routes, models, and dependency list.",
        agent=developer,
    )


def testing_task():
    return Task(
        description="""
Create automated tests for the application.
Ensure endpoints and core features work correctly.
""",
        expected_output="Automated test cases covering core features and API endpoints.",
        agent=qa_engineer,
    )


def review_task():
    return Task(
        description="""
Review the code and improve:
readability
performance
documentation
""",
        expected_output="A review report with concrete improvements for readability, performance, and documentation.",
        agent=reviewer,
    )
