from google.adk.agents import Agent
import os
from dotenv import load_dotenv

# Load credentials from .env file
load_dotenv()
geodb_api_key = os.getenv("GEODB_API_KEY")

if not geodb_api_key:
    raise ValueError("Missing GeoDB API key. Please set GEODB_API_KEY in .env file.")

# Curated list of Swiss destinations
swiss_destinations = [
    {
        "name": "Zurich",
        "region": "Canton of Zurich",
        "description": "Switzerland's largest city, known for its vibrant arts scene, historic Old Town, and lakeside beauty."
    },
    {
        "name": "Lucerne",
        "region": "Canton of Lucerne",
        "description": "A picturesque city with medieval architecture, the iconic Chapel Bridge, and stunning views of Lake Lucerne."
    },
    {
        "name": "Zermatt",
        "region": "Canton of Valais",
        "description": "A mountain resort famed for skiing, hiking, and the majestic Matterhorn peak."
    },
    {
        "name": "Interlaken",
        "region": "Canton of Bern",
        "description": "Nestled between two lakes, it's a hub for adventure sports and gateway to the Jungfrau region."
    },
    {
        "name": "Geneva",
        "region": "Canton of Geneva",
        "description": "A cosmopolitan city on Lake Geneva, home to the UN, luxury shopping, and the Jet d’Eau fountain."
    },
    {
        "name": "Bern",
        "region": "Canton of Bern",
        "description": "The capital city with a UNESCO-listed medieval old town and the famous Zytglogge clock tower."
    },
    {
        "name": "Lausanne",
        "region": "Canton of Vaud",
        "description": "A lively lakeside city known for its Olympic Museum and vibrant student culture."
    },
    {
        "name": "Jungfraujoch",
        "region": "Bernese Alps",
        "description": "Known as the 'Top of Europe', offering panoramic alpine views and glacier experiences."
    }
]

# Function to return Swiss travel info
def get_swiss_destinations() -> str:
    output = ["🇨🇭 Top Places to Visit in Switzerland:"]
    for place in swiss_destinations:
        output.append(
            f"🏞️ {place['name']} ({place['region']}): {place['description']}"
        )
    return "\n\n".join(output)

# Tool function for the agent
def travel_tool(query: str) -> str:
    if "switzerland" in query.lower():
        return get_swiss_destinations()
    elif "visit" in query.lower() or "travel" in query.lower() or "destination" in query.lower():
        keyword = query.split()[-1]
        return f"Try asking about Switzerland or a specific city like 'Zurich' or 'Zermatt'."
    else:
        return "Try asking about travel destinations or places to visit in Switzerland."

# Define the TravelAgent
travel_agent = Agent(
    name="TravelAgent",
    model="gemini-2.5-flash",
    description="Your travel companion for exploring cities and destinations.",
    instruction="You are a travel expert. Use travel_tool to answer queries about places to visit in Switzerland.",
    tools=[travel_tool]
)

# Optional: expose root agent
root_agent = travel_agent