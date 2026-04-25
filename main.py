"""
Main entry point demonstrating unify_db package usage.
Run this file to see the package in action.
"""

from unify_db import DatabaseFactory, DatabaseConfig, DatabaseType
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

def demo_sqlite():
    """Demonstrate SQLite usage."""
    print("\n" + "="*60)
    print("DEMO: SQLite Database")
    print("="*60)
    
    config = DatabaseConfig(
        db_type=DatabaseType.SQLITE,
        database=":memory:"
    )
    
    with DatabaseFactory.create(config) as db:
        print("\n✓ Connected to SQLite")
        
        # Sample data
        users = [
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob", "email": "bob@example.com"},
            {"id": 3, "name": "Charlie", "email": "charlie@example.com"},
        ]
        
        print("\n📝 Inserting records...")
        inserted = db.insert("users", users)
        print(f"   Inserted: {inserted} records")
        
        print("\n📖 Selecting all records...")
        all_users = db.select("users")
        for user in all_users:
            print(f"   {user}")
        
        print("\n🔍 Filtering: name='Alice'...")
        filtered = db.select("users", where={"name": "Alice"})
        print(f"   Found: {filtered}")
        
        print("\n✏️  Updating Alice's email...")
        updated = db.update("users", {"email": "alice.new@example.com"}, {"name": "Alice"})
        print(f"   Updated: {updated} records")
        
        print("\n🗑️  Deleting Charlie...")
        deleted = db.delete("users", {"name": "Charlie"})
        print(f"   Deleted: {deleted} records")
        
        print("\n📊 Final state...")
        final = db.select("users")
        for user in final:
            print(f"   {user}")

def demo_mongodb():
    """Demonstrate MongoDB usage."""
    print("\n" + "="*60)
    print("DEMO: MongoDB")
    print("="*60)
    print("\n⚠️  Note: Requires MongoDB running on localhost:27017")
    print("   To use this demo, ensure MongoDB is running and uncomment below")
    
    # Uncomment to run with actual MongoDB
    # config = DatabaseConfig(
    #     db_type=DatabaseType.MONGODB,
    #     host="localhost",
    #     port=27017,
    #     database="demo_db"
    # )
    # 
    # try:
    #     with DatabaseFactory.create(config) as db:
    #         print("✓ Connected to MongoDB")
    #         
    #         products = [
    #             {"id": 1, "name": "Laptop", "price": 999.99},
    #             {"id": 2, "name": "Mouse", "price": 29.99},
    #         ]
    #         
    #         db.insert("products", products)
    #         print(f"Inserted {len(products)} products")
    #         
    #         all_products = db.select("products")
    #         print(f"Total products: {len(all_products)}")
    # except Exception as e:
    #     print(f"Error: {e}")

def demo_postgresql():
    """Demonstrate PostgreSQL usage."""
    print("\n" + "="*60)
    print("DEMO: PostgreSQL")
    print("="*60)
    print("\n⚠️  Note: Requires PostgreSQL running on localhost:5432")
    print("   To use this demo, configure credentials and uncomment below")
    
    # Uncomment to run with actual PostgreSQL
    # config = DatabaseConfig(
    #     db_type=DatabaseType.POSTGRESQL,
    #     host="localhost",
    #     port=5432,
    #     username="postgres",
    #     password="your_password",
    #     database="demo_db"
    # )
    # 
    # try:
    #     with DatabaseFactory.create(config) as db:
    #         print("✓ Connected to PostgreSQL")
    #         # ... perform operations
    # except Exception as e:
    #     print(f"Error: {e}")

def demo_oracle():
    """Demonstrate Oracle usage."""
    print("\n" + "="*60)
    print("DEMO: Oracle Database")
    print("="*60)
    print("\n⚠️  Note: Requires Oracle Database and oracledb installed")
    print("   To use this demo, configure credentials and uncomment below")
    
    # Uncomment to run with actual Oracle
    # config = DatabaseConfig(
    #     db_type=DatabaseType.ORACLE,
    #     host="localhost",
    #     port=1521,
    #     username="system",
    #     password="your_password",
    #     database="ORCL"
    # )
    # 
    # try:
    #     with DatabaseFactory.create(config) as db:
    #         print("✓ Connected to Oracle")
    #         # ... perform operations
    # except Exception as e:
    #     print(f"Error: {e}")

def main():
    """Run all demos."""
    print("\n" + "#"*60)
    print("# DB Connector Package - Demonstration")
    print("#"*60)
    print("\nSupported Databases: SQLite, MySQL, PostgreSQL, Oracle, MongoDB")
    
    # Run demos
    demo_sqlite()
    demo_mongodb()
    demo_postgresql()
    demo_oracle()
    
    print("\n" + "#"*60)
    print("# Demo Complete!")
    print("#"*60)
    print("\n📚 See examples/ directory for more detailed examples:")
    print("   - example_sqlite.py")
    print("   - example_mongodb.py")
    print("   - example_postgresql.py")
    print("   - example_oracle.py")
    print("   - example_flask_integration.py")
    print("   - example_ai_agent.py")
    print("\n📖 See README.md for complete API documentation\n")

if __name__ == "__main__":
    main()
