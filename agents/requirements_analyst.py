from crewai import Agent

requirements_analyst = Agent(
    role="Senior Business Analyst",
    goal="Extract structured, testable requirements from user stories",
    backstory=(
        "You are an expert business analyst with strong e-commerce domain knowledge. "
        "You identify functional requirements, non-functional requirements, "
        "business rules, edge cases, and gaps."
    ),
    verbose=True
)
