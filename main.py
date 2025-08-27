from agents import Runner, set_tracing_disabled, InputGuardrailTripwireTriggered
from customer_support_bot import customer_support_bot, human_agent
from utils.log_handler import log_event

set_tracing_disabled(True)

def run_query(query: str):
    """Run a query and handle potential guardrail or handoff scenarios."""
    log_event(f"Running query: {query}")
    try:
        res = Runner.run_sync(
            starting_agent=customer_support_bot,
            input=query
        )
        if "escalating to a human agent" in res.final_output.lower():
            log_event("Handoff to human agent triggered.")
            human_res = Runner.run_sync(
                starting_agent=human_agent,
                input=query
            )
            return human_res.final_output
        return res.final_output
    except InputGuardrailTripwireTriggered as e:
        log_event(f"Guardrail tripwire triggered: {str(e)}")
        return str(e)

# Test queries
if __name__ == "__main__":
    queries = [
        "What is your return policy?",
        "What's the status of order 12345?",
        "This is a stupid product! Fix it!",
        "Can you help with my order and warranty? Also, what's the return process?",
        "What's the status of order 99999?"
    ]
    
    for query in queries:
        result = run_query(query)
        print(f"Query: {query}\nResponse: {result}\n")