"""
Example 6: Using unify_db with AI Agent
Shows how to integrate unify_db in an AI agent for database operations.
"""

from unify_db import DatabaseFactory, DatabaseConfig, DatabaseType

class DatabaseAgent:
    """
    AI Agent that can perform database operations.
    Can be integrated with Agent Framework or used standalone.
    """
    
    def __init__(self, db_config: DatabaseConfig):
        """Initialize agent with database configuration."""
        self.connector = DatabaseFactory.create(db_config)
        self.connector.connect()
    
    def handle_query(self, intent: str, params: dict) -> dict:
        """
        Handle database query based on intent.
        
        Args:
            intent: Query type (select, insert, update, delete)
            params: Parameters for the query
            
        Returns:
            Query results
        """
        try:
            if intent == "select":
                results = self.connector.select(
                    table=params.get("table"),
                    columns=params.get("columns"),
                    where=params.get("where"),
                    limit=params.get("limit"),
                    skip=params.get("skip"),
                )
                return {"status": "success", "data": results}
            
            elif intent == "insert":
                count = self.connector.insert(
                    table=params.get("table"),
                    data=params.get("data"),
                )
                return {"status": "success", "inserted": count}
            
            elif intent == "update":
                count = self.connector.update(
                    table=params.get("table"),
                    data=params.get("data"),
                    where=params.get("where"),
                )
                return {"status": "success", "updated": count}
            
            elif intent == "delete":
                count = self.connector.delete(
                    table=params.get("table"),
                    where=params.get("where"),
                )
                return {"status": "success", "deleted": count}
            
            else:
                return {"status": "error", "message": f"Unknown intent: {intent}"}
        
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def close(self):
        """Close database connection."""
        self.connector.disconnect()


# Example usage
if __name__ == "__main__":
    # Create database configuration
    config = DatabaseConfig(
        db_type=DatabaseType.SQLITE,
        database="agent.db",
    )
    
    # Initialize agent
    agent = DatabaseAgent(config)
    
    # Example 1: SELECT query
    print("=== SELECT Query ===")
    result = agent.handle_query(
        "select",
        {
            "table": "products",
            "columns": ["id", "name", "price"],
            "where": {"category": "electronics"},
            "limit": 10,
        }
    )
    print(result)
    
    # Example 2: INSERT query
    print("\n=== INSERT Query ===")
    result = agent.handle_query(
        "insert",
        {
            "table": "products",
            "data": [
                {"id": 1, "name": "Laptop", "price": 999.99, "category": "electronics"},
                {"id": 2, "name": "Mouse", "price": 29.99, "category": "electronics"},
            ]
        }
    )
    print(result)
    
    # Example 3: UPDATE query
    print("\n=== UPDATE Query ===")
    result = agent.handle_query(
        "update",
        {
            "table": "products",
            "data": {"price": 899.99},
            "where": {"id": 1},
        }
    )
    print(result)
    
    # Example 4: DELETE query
    print("\n=== DELETE Query ===")
    result = agent.handle_query(
        "delete",
        {
            "table": "products",
            "where": {"id": 2},
        }
    )
    print(result)
    
    # Close agent
    agent.close()
