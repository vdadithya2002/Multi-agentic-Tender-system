from google.adk.agents import Agent

strategy_advantage_agent = Agent(
    name="Strategy_Advantage_Agent",
    model="gemini-2.5-flash",
    description=(
        "Analyzes MSME profile and tender rules to generate "
        "bidding strategy using Indian MSME procurement policies."
    ),
    tools=[]
)
