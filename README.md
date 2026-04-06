# Enterprise Text-to-SQL Analytics System

## Business Problem
In enterprises, business users (finance teams, operations managers, analysts) often struggle to write SQL queries to extract insights from databases. This leads to delays, dependency on data teams, and inefficiencies in decision-making.

This GenAI-powered system allows users to ask questions in natural language (e.g., “What is the total revenue for Q4?”), automatically convert them into accurate SQL queries, execute them securely on a database, and return results in a readable format along with an English explanation of the logic used.

## Architecture

```text
User Query ──> Schema Understanding ──> Prompt Engineering ──> LLM 
                                                                │
Database <─── Executed Results <─── Validation Layer <─── SQL Query
│
└──> Result DataFrame + Plain English Explanation
```

## Tech Stack
- **Language**: Python
- **UI Framework**: Streamlit
- **LLM Context**: LangChain
- **LLM Provider**: Google Gemini (via `langchain-google-genai`)
- **Database**: SQLite (scalable to PostgreSQL/MySQL via SQLAlchemy)

## Setup Instructions

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate the sample database:**
   ```bash
   python db_setup.py
   ```
   This creates a file called `enterprise_data.db` containing simulated business data (`customers`, `products`, `sales_transactions`).

3. **Get a Free API Key:**
   Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey). You can place this in a `.env` file (`GEMINI_API_KEY=your_key`) or paste it directly in the UI.

4. **Run the App:**
   ```bash
   streamlit run app.py
   ```

## Security Practices
- **Read-Only Emulation**: The system executes dynamically generated SQL against the database.
- **Query Validation**: Built-in Python layer intercepts SQL before execution to explicitly reject `DROP`, `DELETE`, `UPDATE`, `INSERT`, and requires a `SELECT` statement.

## Example Queries
- "Show me the top 5 customers by total amount spent."
- "What was the total revenue for 'Software' products?"
- "Which region has the highest number of customers?"

---
*Placeholder for Screenshots*
![App Screenshot](screenshot.png)
