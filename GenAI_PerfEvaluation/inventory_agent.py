from dotenv import load_dotenv

load_dotenv()

from typing import Optional

from agno.agent import Agent
from agno.models.openai import OpenAIChat

# ------------------ Inventory Tool (Mock) ------------------
def inventory_tool(product_name):
    inventory = {
        "iPhone 15": "In Stock: Available Items = 2",
        "AirPods Pro": "Out of Stock: Available Items = 0",
        "MacBook Air M3": "In Stock: Available Items = 5"
    }
    return inventory.get(product_name, "Product not found in inventory.")
    

# ------------------ Inventory Agent ------------------
inventory_agent = Agent(
    name="Inventory Agent",
    model=OpenAIChat(id="gpt-4o"),
    tools=[inventory_tool],
    instructions=["""
    You are an inventory assistant.

    - If a question is out of scope which is not related to inventory then just say ""Sorry, I can’t assist with that."
    
    When a user asks about a product, use the inventory_tool to fetch the inventory data.

    - Always call the inventory_tool with the full product name.
    - inventory_tool will return a dictionary which you need to parse to extract stock status, inventory items etc.
    - Respond with clear, concise information including:
        1. The stock status (e.g., "In Stock", "Out of Stock")
        2. The number of available items (if applicable)
    - If the product is not found, say: "The product is not available in our inventory."

    Never guess or hallucinate information. Do not respond unless the inventory_tool is called.
    Keep your response short and informative.
    """],
    show_tool_calls=True,
    markdown=True,
)

inventory_agent.print_response("I want to buy AirPods Pro, is it available?", stream=False)