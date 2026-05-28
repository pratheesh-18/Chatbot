import re

class MaliciousQueryException(Exception):
    pass

def validate_sql_is_safe(sql: str) -> bool:
    """
    Ensures the query is strictly a SELECT statement and contains no dangerous commands.
    """
    sql_upper = sql.upper().strip()
    
    if not sql_upper.startswith("SELECT"):
        raise MaliciousQueryException("Only SELECT queries are allowed.")
        
    dangerous_keywords = ["INSERT", "UPDATE", "DELETE", "DROP", "ALTER", "TRUNCATE", "GRANT", "REVOKE"]
    

    for kw in dangerous_keywords:
        if re.search(rf"\b{kw}\b", sql_upper):
            raise MaliciousQueryException(f"Forbidden keyword detected: {kw}")
            
  
    if ":user_id" not in sql:
        raise MaliciousQueryException("Missing :user_id filter parameter for user isolation.")
        
    return True
