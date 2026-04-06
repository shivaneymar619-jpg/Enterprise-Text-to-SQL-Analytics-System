def validate_sql(query: str) -> tuple[bool, str]:
    """
    Validates the generated SQL query for security risks.
    Returns a tuple: (is_valid: bool, error_message: str)
    
    Security strategy:
    1. Only allow SELECT statements (read-only action).
    2. Explicitly block destructive commands like DROP, DELETE, UPDATE.
    """
    if not query:
        return False, "Query is empty."
        
    query_upper = query.upper().strip()
    
    # Check if the query is just the fallback INVALID_QUERY
    if "INVALID_QUERY" in query_upper:
        return False, "The AI could not generate a valid query for this question."
    
    # Ensure it starts with SELECT or WITH
    if not (query_upper.startswith("SELECT") or query_upper.startswith("WITH")):
        return False, "Only SELECT queries are allowed."
        
    # Blocklist of dangerous SQL keywords
    dangerous_keywords = [
        "DROP", "DELETE", "UPDATE", "INSERT", "ALTER", 
        "TRUNCATE", "GRANT", "REVOKE", "EXEC", "CREATE"
    ]
    
    # Simple regex or token check
    # We pad the query with spaces and check if the dangerous keyword exists as a whole word
    import re
    for word in dangerous_keywords:
        # Check if word exists as a whole word boundary
        pattern = r"\b" + word + r"\b"
        if re.search(pattern, query_upper):
            return False, f"Security Error: Query contains dangerous keyword '{word}'."
            
    return True, "Valid"
