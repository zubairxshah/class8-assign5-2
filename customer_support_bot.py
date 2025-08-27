from agents import Agent, ModelSettings
from my_config.gemini_config import MODEL
from guardrail_function.guardrail_function import guardrail_input_function
from order_data.order_data import get_order_status
from utils.log_handler import log_event
from data_schema.myDataSchema import MyDataType
from typing import Optional

# Simulated FAQ database
FAQS = {
    "return policy": "Our return policy allows returns within 30 days of purchase with a receipt.",
    "shipping": "We offer free shipping on orders over $50. Standard delivery takes 5-7 business days.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects."
}

def extract_faq_topic(query: str) -> Optional[str]:
    """Extract FAQ topic from query."""
    query = query.lower()
    for topic in FAQS.keys():
        if topic in query:
            return topic
    return None

def is_complex_query(query: str) -> bool:
    """Determine if the query is too complex for the bot."""
    # Simple heuristic: queries with multiple questions or specific keywords
    return "?" in query and query.count("?") > 1 or "escalate" in query.lower()

def handle_query(query: str, customer_id: str) -> str:
    """Handle the main query logic for the bot."""
    log_event(f"Processing query: {query} for customer_id: {customer_id}")
    
    # Check for FAQ
    faq_topic = extract_faq_topic(query)
    if faq_topic:
        log_event(f"FAQ topic '{faq_topic}' matched.")
        return FAQS[faq_topic]
    
    # Check for complex query
    if is_complex_query(query):
        log_event("Complex query detected, escalating to human agent.")
        return "This query is complex. Escalating to a human agent."
    
    # Default response
    return "I'm not sure how to answer that. Could you clarify or ask about our return policy, shipping, warranty, or order status?"

# Guardrail agent for additional validation
guardrail_agent = Agent(
    name="Guardrail Agent for Customer Support",
    instructions="""
    You are a guardrail agent that validates customer support queries.
    Check if the query is relevant to customer support (e.g., FAQs, order status).
    Return a structured response indicating if the query is valid.
    Complex queries (e.g., multiple questions or unrelated topics) should be marked for escalation.
    """,
    model=MODEL,
    output_type=MyDataType
)

# Main customer support bot
customer_support_bot = Agent(
    name="Customer Support Bot",
    instructions="""
    You are a friendly customer support assistant for an e-commerce store.
    Your tasks:
    - Answer FAQs about return policy, shipping, or warranty.
    - Check order status for these order IDs: 12345 (Laptop - Shipped), 67890 (Headphones - Processing), 11111 (Smartphone - Delivered)
    - Escalate to a human agent for complex queries or negative sentiment.
    - Be polite, professional, and concise.
    If you can't answer a query, suggest escalation or provide a general response.
    """,
    model=MODEL,
    input_guardrails=[guardrail_input_function],
    output_guardrails=[]
)

# Human agent for escalations
human_agent = Agent(
    name="Human Agent",
    instructions="""
    You are a human customer support agent.
    Handle complex queries or cases where the customer expresses negative sentiment.
    Respond empathetically and offer to resolve the issue via email or phone.
    """,
    model=MODEL,
    output_guardrails=[]
)