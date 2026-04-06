from langchain_core.prompts import PromptTemplate

# Prompt Engineering Strategy:
# 1. Provide the exact database schema so the LLM knows the tables and columns.
# 2. Instruct the LLM to write ONLY valid SQL, no markdown, no conversational text.
# 3. Give rules (e.g., use SQLite syntax).

TEXT_TO_SQL_PROMPT = PromptTemplate(
    input_variables=["schema", "question"],
    template="""You are a senior database administrator and SQL expert.
Your task is to write a valid SQLite SQL query to answer the user's question.

Here is the database schema:
{schema}

Rules:
1. ONLY return the SQL query. Do not include any explanations or markdown formatting like ```sql.
2. Use standard SQLite syntax.
3. If the question cannot be answered with the given schema, simply return "INVALID_QUERY".
4. Make sure to use correct JOINs if multiple tables are needed.

User Question: {question}

SQL Query:"""
)

# Prompt for generating a human-readable explanation of the SQL
EXPLANATION_PROMPT = PromptTemplate(
    input_variables=["question", "sql_query"],
    template="""You are a helpful data analyst. A user asked a business question, and we generated a SQL query to answer it.
Your task is to explain, in simple English, how the SQL query logic works to answer their question. 
Do not mention technical terms like "JOIN" or "GROUP BY" if possible, just explain what data is being fetched.

User Question: {question}
SQL Query: {sql_query}

Explanation:"""
)
