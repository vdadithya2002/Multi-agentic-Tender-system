from google.adk.agents import Agent

tender_understanding_agent = Agent(
    name="Tender_Understanding_Agent",
    model="gemini-2.5-flash",
    description=(
        "Reads tender documents and extracts key procurement clauses "
        "in structured form without providing strategy or advice."
    ),
    tools=[]
)
