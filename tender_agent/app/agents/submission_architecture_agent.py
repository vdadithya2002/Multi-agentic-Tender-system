from google.adk.agents import Agent

submission_architecture_agent = Agent(
    name="Submission_Architecture_Agent",
    model="gemini-2.5-flash",
    description=(
        "Designs a strict, portal-compliant folder and file structure "
        "for tender submission based on compliance rules."
    ),
    tools=[]
)
