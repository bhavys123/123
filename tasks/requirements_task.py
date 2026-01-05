from crewai import Task
from agents.requirements_analyst import requirements_analyst

requirements_task = Task(
    description="""
Analyze the user story and extract:
- Functional requirements
- Non-functional requirements
- Business rules
- Edge cases
- Gaps

User Story:
{user_story}

IMPORTANT:
- Output MUST be valid JSON only
- Do not add explanations
""",
    expected_output="""
{
  "functional_requirements": [],
  "non_functional_requirements": [],
  "business_rules": [],
  "edge_cases": [],
  "gaps_identified": []
}
""",
    agent=requirements_analyst
)
