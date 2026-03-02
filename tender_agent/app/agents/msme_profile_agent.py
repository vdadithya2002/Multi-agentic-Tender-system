from google.adk.agents import Agent

msme_profile_agent = Agent(
    name="MSME_Profile_Agent",
    model="rule-based",
    description=(
        "Normalizes and structures MSME profile data to be used "
        "as stable context for all downstream agents."
    ),
    tools=[]
)
