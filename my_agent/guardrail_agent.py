from agents import Agent
from my_config.gemini_config import MODEL
from data_schema.myDataSchema import MyDataType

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