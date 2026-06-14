from google.adk.agents.llm_agent import Agent

def calculate_local_tax(price: float) -> dict:
    """Calculates a 10% tax for a given price."""
    return {"tax": price * 0.10}

root_agent = Agent(
    name="finance_assistant",
    model="gemini-2.5-flash",
    instruction="You help the user with basic financial math. Use the calculate_local_tax tool.",
    tools=[calculate_local_tax],
)