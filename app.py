import streamlit as st
import pandas as pd
from sql_generator import generate_sql
from query_validator import validate_sql
from db_executor import execute_query
from explanation_generator import generate_explanation
import os
from dotenv import load_dotenv

load_dotenv(override=True)

st.set_page_config(page_title="Enterprise Text-to-SQL Analytics", page_icon="📊", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

[data-testid="stAppViewContainer"] {
    background: linear-gradient(180deg, #F2FBF9 0%, #EAF6FB 100%);
}

[data-testid="stSidebar"] {
    background: linear-gradient(160deg, #2EC4B6 0%, #4A90D9 100%);
}
[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}
[data-testid="stSidebar"] input {
    color: #FFFFFF !important;
    background-color: rgba(255,255,255,0.15) !important;
    border-radius: 14px !important;
    border: 1px solid rgba(255,255,255,0.35) !important;
}
[data-testid="stSidebar"] [data-testid="stCheckbox"] {
    background-color: rgba(255,255,255,0.12);
    border-radius: 12px;
    padding: 0.4em 0.6em;
}

h1 {
    color: #1F8A7A;
    font-weight: 700;
}
h2, h3 {
    color: #1F8A7A;
    font-weight: 600;
}

.stButton > button {
    background: linear-gradient(135deg, #2EC4B6 0%, #4A90D9 100%);
    color: #FFFFFF;
    border: none;
    border-radius: 999px;
    padding: 0.6em 1.8em;
    font-weight: 600;
    box-shadow: 0 8px 20px rgba(46, 196, 182, 0.35);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 26px rgba(46, 196, 182, 0.45);
    color: #FFFFFF;
}

.stTextInput input {
    border-radius: 14px !important;
    border: 1px solid #D9EDEA !important;
    padding: 0.6em 1em !important;
}

[data-testid="stLayoutWrapper"] > [data-testid="stVerticalBlock"] {
    border-radius: 20px !important;
    border-color: #D9EDEA !important;
    box-shadow: 0 6px 20px rgba(31, 138, 122, 0.08) !important;
    background-color: #FFFFFF;
    padding: 1.2em;
}

[data-testid="stCodeBlock"], [data-testid="stDataFrame"] {
    border-radius: 16px !important;
    overflow: hidden;
}

.stAlert {
    border-radius: 16px !important;
}
</style>
""", unsafe_allow_html=True)

st.title("📊 Enterprise Text-to-SQL Analytics System")
st.markdown("Ask business questions in natural language and get instant data insights securely.")

# Sidebar for config and info
with st.sidebar:
    st.header("Configuration")
    
    api_key_input = st.text_input("Gemini API Key", type="password", help="Enter your Gemini API Key here or place it in a .env file.")
    env_api_key = os.getenv("GEMINI_API_KEY")
    
    # Logic to prioritize the key
    final_api_key = api_key_input if api_key_input else env_api_key
    
    if final_api_key:
        st.success("Gemini API Key provided! 🔒", icon="🚀")
    else:
        st.warning("Please provide a Gemini API Key to continue.", icon="⚠️")
    
    st.markdown("---")
    use_mock = st.checkbox("✨ Use Mock Mode (No API Key needed)", value=False, help="Enable this to simulate the prompt execution without needing an API key.")
    
    st.markdown("---")
    st.subheader("Example Queries:")
    st.markdown("- *Show me the top 5 customers by total amount spent.*")
    st.markdown("- *What was the total revenue for 'Software' products?*")
    st.markdown("- *List the names of customers who bought 'Cloud Server Pro'.*")
    st.markdown("- *What is the total revenue for Q4 of 2023?*")

# Main Interface
user_query = st.text_input("What would you like to know about the business data?", placeholder="e.g. Total revenue for last month")

if st.button("Generate Insights"):
    if not user_query:
        st.warning("Please enter a question.")
    else:
        with st.spinner("Generating SQL query using Gemini... (This might take a few seconds)"):
            try:
                # 1. Generate SQL
                sql_query = generate_sql(user_query, api_key=final_api_key, mock=use_mock)
            except Exception as e:
                st.error(f"Error generating SQL: {str(e)}")
                st.stop()
            
        with st.container(border=True):
            st.subheader("1. Generated SQL Query")
            st.code(sql_query, language="sql")

        # 2. Validate SQL
        is_valid, validation_msg = validate_sql(sql_query)

        if not is_valid:
            st.error(f"⚠️ Security Validation Failed: {validation_msg}")
            st.stop()
        else:
            st.success("✅ Query is valid and safe to execute.")

        with st.spinner("Executing query and analyzing results..."):
            # 3. Execute Query
            df, db_error = execute_query(sql_query)

            if db_error:
                st.error(f"Database Execution Error: {db_error}")
            else:
                # 4. Show Data
                with st.container(border=True):
                    st.subheader("2. Data Results")
                    if df.empty:
                        st.info("The query executed successfully but returned no results.")
                    else:
                        st.dataframe(df, use_container_width=True)

                # 5. Generate Explanation
                explanation = generate_explanation(user_query, sql_query, api_key=final_api_key, mock=use_mock)

                with st.container(border=True):
                    st.subheader("3. AI Explanation")
                    st.info(explanation)
