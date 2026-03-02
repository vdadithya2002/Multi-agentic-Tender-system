from google.adk.agents import Agent

tender_discovery_agent = Agent(
    name="Tender_Discovery_Agent",
    model="rule-based",
    description=(
        "Identifies and prioritizes government tenders that match an MSME’s "
        "products and MSME policy advantages."
    ),
    tools=[]
)
