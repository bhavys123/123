from crewai import Crew
from agents.requirements_analyst import requirements_analyst
from agents.test_case_designer import test_case_designer
from tasks.requirements_task import requirements_task
from tasks.test_case_task import test_case_task

USER_STORY = """
As a customer, I want to add products to my shopping cart and modify quantities,
so that I can purchase multiple items in a single order.
"""

crew_a = Crew(
    agents=[requirements_analyst],
    tasks=[requirements_task],
    verbose=True
)

requirements_output = crew_a.kickoff(
    inputs={"user_story": USER_STORY}
)

with open("output/requirements_output.json", "w") as f:
    f.write(requirements_output)

crew_b = Crew(
    agents=[test_case_designer],
    tasks=[test_case_task],
    verbose=True
)

test_cases_output = crew_b.kickoff(
    inputs={"requirements_json": requirements_output}
)

with open("output/test_cases_output.json", "w") as f:
    f.write(test_cases_output)

print("✅ Srujan Solutions – QA Agents workflow completed")
