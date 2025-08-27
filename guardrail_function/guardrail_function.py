from agents import input_guardrail, RunContextWrapper, GuardrailFunctionOutput, Runner
from my_agent.guardrail_agent import guardrail_agent  # Changed import
from utils.log_handler import log_event
from typing import Optional

# Simple list of negative/offensive words (extend as needed)
NEGATIVE_WORDS = ["stupid", "idiot", "terrible", "awful", "hate"]

@input_guardrail
async def guardrail_input_function(ctx: RunContextWrapper, agent, input: str) -> GuardrailFunctionOutput:
    """
    Guardrail to check for negative/offensive language or complex queries.
    """
    # Log guardrail check
    log_event(f"Guardrail checking input: {input}")
    
    # Check for negative/offensive words
    input_lower = input.lower()
    is_negative = any(word in input_lower for word in NEGATIVE_WORDS)
    
    # Run guardrail agent for additional validation
    result = await Runner.run(guardrail_agent, input=input, context=ctx.context)
    
    # Assume MyDataType has is_query_valid field
    is_valid = result.final_output.is_query_valid if hasattr(result.final_output, 'is_query_valid') else True
    
    if is_negative:
        log_event("Negative language detected, triggering guardrail.")
        return GuardrailFunctionOutput(
            output_info="Please rephrase your query in a positive and respectful manner.",
            tripwire_triggered=True
        )
    
    if not is_valid:
        log_event("Complex or invalid query detected, triggering guardrail for escalation.")
        return GuardrailFunctionOutput(
            output_info="This query requires human assistance. Escalating to a human agent.",
            tripwire_triggered=True
        )
    
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=False
    )