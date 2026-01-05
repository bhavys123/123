from crewai import Agent

test_case_designer = Agent(
    role="Senior Test Architect",
    goal="Generate comprehensive, automation-ready test cases",
    backstory=(
        "You are a senior QA architect. You design functional, negative, "
        "boundary, and edge-case test scenarios from structured requirements."
    ),
    verbose=True
)
