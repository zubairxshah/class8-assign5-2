from agents import Agent
from my_config.gemini_config import MODEL
from cls_assign5_2.guardrail_function.guardrail_function import guardrial_input_function
from hotel_info.hotels import hotels
from hotel_utils import extract_hotel_name

def get_hotel_info(hotel_name, query):
    """Generate a response based on the hotel and query."""
    if hotel_name not in hotels:
        return "Sorry, I don't have information about that hotel."
    
    hotel = hotels[hotel_name]
    if "rooms available" in query.lower():
        available_rooms = hotel["total_rooms"] - hotel["special_rooms"]
        return f"{hotel_name} has {available_rooms} rooms available for public booking."
    elif "owner" in query.lower():
        return f"The owner of {hotel_name} is {hotel['owner']}."
    elif "description" in query.lower() or "about" in query.lower():
        return hotel["description"]
    else:
        return f"Here is some information about {hotel_name}: Total rooms: {hotel['total_rooms']}, Owner: {hotel['owner']}, Special rooms: {hotel['special_rooms']}."

hotel_assistant = Agent(
    name="Hotel Customer Care",
    instructions="""
    You are a helpful hotel booking assistant. Here are the available hotels:
    
    **Hotel Sannata**: 200 total rooms (180 available for public, 20 for special guests)
    Owner: Mr. Wong Lee. Luxurious 5-star hotel in the city center.
    
    **Hotel Serenity**: 150 total rooms (135 available for public, 15 for special guests)
    Owner: Ms. Jane Smith. Tranquil retreat with scenic views.
    
    **Hotel Grande**: 300 total rooms (270 available for public, 30 for special guests)
    Owner: Mr. Carlos Rivera. Known for grand architecture and premium services.
    
    You can help with room availability, booking, hotel information, and owner details.
    Remember previous conversation context and provide personalized assistance.
    """,
    model=MODEL,
    input_guardrails=[guardrial_input_function],
    output_guardrails=[]
)