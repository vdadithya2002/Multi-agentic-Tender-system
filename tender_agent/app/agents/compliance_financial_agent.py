from google.adk.agents import Agent

compliance_financial_agent = Agent(
    name="Compliance_Financial_Agent",
    model="gemini-2.5-flash",
    description=(
        "Generates tender-compliant Fee, Technical, and Financial "
        "submission instructions based on strategy and tender rules."
    ),
    tools=[]

    
)

