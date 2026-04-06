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
                st.subheader("2. Data Results")
                if df.empty:
                    st.info("The query executed successfully but returned no results.")
                else:
                    st.dataframe(df, use_container_width=True)
                
                # 5. Generate Explanation
                explanation = generate_explanation(user_query, sql_query, api_key=final_api_key, mock=use_mock)
                
                st.subheader("3. AI Explanation")
                st.info(explanation)
