from google.adk.agents import Agent

test_agent = Agent(
    name="test_agent",
    model="gemini-2.5-pro",
    description="ADK installation test",
)

print("ADK Agent created successfully")
