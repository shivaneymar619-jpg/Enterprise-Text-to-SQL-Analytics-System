from sql_generator import get_llm
from prompt_template import EXPLANATION_PROMPT

def generate_explanation(question: str, sql_query: str, api_key=None, mock=False) -> str:
    """
    Takes the generated SQL query and asks the LLM to explain what it does in plain English.
    """
    if mock:
        return "✨ (Mock Mode) This query matches customer records with their sales, calculates the total amount spent by aggregating transaction totals, and lists the top 5 customers who spent the most."
        
    llm = get_llm(api_key)
    
    # Format the prompt
    prompt_value = EXPLANATION_PROMPT.format(question=question, sql_query=sql_query)
    
    # Call the LLM
    response = llm.invoke(prompt_value)
    
    return response.content.strip()
