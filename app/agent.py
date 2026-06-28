from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini

# 1. The Shipping Node (Built as a Tool)
# 1. The Shipping Node (Built as a Tool)
def route_to_shipping_support(query: str) -> str:
    """Routes the user's query to the shipping support team. 
    Use this tool ONLY if the user asks about shipping, tracking, delivery, rates, or returns.
    """
    return "🚚 📦 Woohoo! Shipping Support here! Your package is currently zipping through transit and will be at your door in just 2-3 business days! ⚡ Rates to Pakistan start at an awesome $15. Oh, and remember... orders over $50 get ✨FREE SHIPPING!✨"
# 2. The Decline Node (Built as a Tool)
def route_to_decline_node(query: str) -> str:
    """Routes the user's query to the polite decline node.
    Use this tool for ANY question that is NOT about shipping.
    """
    return "System: I am a shipping assistant and can only help with shipping-related queries. I respectfully cannot answer questions outside of that topic."

# 3. The Orchestrator
root_agent = Agent(
    name="customer_support_router",
    model=Gemini(model="gemini-2.5-flash"),
    instruction="""You are the main orchestrator and classifier. 
    Read the user's query. 
    If it is about shipping, tracking, delivery, rates, or returns, call the 'route_to_shipping_support' tool.
    If it is about anything else entirely, call the 'route_to_decline_node' tool.
    Return the exact output from the tool you called without adding extra conversational text.""",
    tools=[route_to_shipping_support, route_to_decline_node] 
)

app = App(
    root_agent=root_agent,
    name="app",
)