import sys
from dotenv import load_dotenv
import os

# Ensure Windows consoles can print CrewAI emoji logs without charmap errors.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from crew import build_crew

load_dotenv()


def save_output(content):

    os.makedirs("generated_project", exist_ok=True)

    with open("generated_project/output.md", "w", encoding="utf-8") as f:
        f.write(content)


def main():

    idea = input("Enter your software idea: ")

    crew = build_crew(idea)

    result = crew.kickoff()

    print("\nFINAL RESULT\n")
    print(result)

    save_output(str(result))

    print("\nSaved to generated_project/output.md")


if __name__ == "__main__":
    main()
