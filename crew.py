from crewai import Crew
from tasks import requirement_task, design_task, coding_task, testing_task, review_task


def build_crew(idea):

    tasks = [
        requirement_task(idea),
        design_task(),
        coding_task(),
        testing_task(),
        review_task()
    ]

    crew = Crew(
        agents=[task.agent for task in tasks],
        tasks=tasks,
        verbose=True
    )

    return crew