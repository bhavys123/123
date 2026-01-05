from crewai import Task
from agents.test_case_designer import test_case_designer

test_case_task = Task(
    description="""
Generate test cases from the given requirements JSON:
{requirements_json}

Include:
- Functional tests
- Negative tests
- Boundary tests
- Edge cases

Output MUST be valid JSON only.
""",
    expected_output="""
{
  "test_suite_summary": {},
  "test_cases": []
}
""",
    agent=test_case_designer
)
