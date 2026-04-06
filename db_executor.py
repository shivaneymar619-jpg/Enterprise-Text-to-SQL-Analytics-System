import sqlite3
import pandas as pd

def execute_query(sql_query, db_path="enterprise_data.db"):
    """
    Executes a given SQL query on the SQLite database and returns the result as a Pandas DataFrame.
    Returns (DataFrame, error_message)
    """
    try:
        # Create a connection
        conn = sqlite3.connect(db_path)
        
        # Read SQL using Pandas for easy DataFrame conversion
        df = pd.read_sql_query(sql_query, conn)
        conn.close()
        return df, None
        
    except Exception as e:
        return None, str(e)
