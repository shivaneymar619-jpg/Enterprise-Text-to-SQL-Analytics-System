from langchain_google_genai import ChatGoogleGenerativeAI
from schema_loader import get_database_schema
from prompt_template import TEXT_TO_SQL_PROMPT
from dotenv import load_dotenv
import os

load_dotenv(override=True)

def get_llm(api_key=None):
    """Initialize the LLM."""
    if not api_key:
        api_key = os.getenv("GEMINI_API_KEY")
    return ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        temperature=0.0, # Deterministic output for SQL
        google_api_key=api_key
    )

def generate_sql(question: str, api_key=None, mock=False) -> str:
    """
    Takes a natural language question and generates a SQL query.
    """
    if mock:
        # Provide a hardcoded SQL for demonstration if mock mode is on
        return "SELECT c.first_name, c.company, SUM(s.total_amount) as total_spent FROM sales_transactions s JOIN customers c ON s.customer_id = c.customer_id GROUP BY c.customer_id ORDER BY total_spent DESC LIMIT 5;"
        
    llm = get_llm(api_key)
    schema = get_database_schema()
    
    # Format the prompt
    prompt_value = TEXT_TO_SQL_PROMPT.format(schema=schema, question=question)
    
    # Call the LLM
    response = llm.invoke(prompt_value)
    
    # The response content should be the SQL query
    sql_query = response.content.strip()
    
    # Sometimes LLMs wrap code in markdown despite instructions, let's clean it up
    if sql_query.startswith("```sql"):
        sql_query = sql_query[6:]
    if sql_query.startswith("```"):
        sql_query = sql_query[3:]
    if sql_query.endswith("```"):
        sql_query = sql_query[:-3]
        
    return sql_query.strip()
