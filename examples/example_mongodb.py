"""
Example 2: Using MongoDB with unify_db
Demonstrates CRUD operations with MongoDB.
"""

from unify_db import DatabaseFactory, DatabaseConfig, DatabaseType

# Create configuration for MongoDB
config = DatabaseConfig(
    db_type=DatabaseType.MONGODB,
    host="localhost",
    port=27017,
    database="myapp_db",
    # username="user",  # Optional if auth required
    # password="pass",
)

# Create connector using factory
connector = DatabaseFactory.create(config)

# Use context manager
with connector:
    # INSERT: Add documents
    products_data = [
        {"id": 1, "name": "Laptop", "price": 999.99, "stock": 5},
        {"id": 2, "name": "Mouse", "price": 29.99, "stock": 50},
        {"id": 3, "name": "Keyboard", "price": 79.99, "stock": 20},
    ]
    
    inserted = connector.insert("products", products_data)
    print(f"✓ Inserted {inserted} documents")
    
    # SELECT: Retrieve all documents
    all_products = connector.select("products")
    print(f"\n✓ All products:")
    for product in all_products:
        print(f"  {product}")
    
    # SELECT: With filter
    expensive = connector.select("products", where={"price": {"$gt": 50}})
    print(f"\n✓ Products over $50:")
    for product in expensive:
        print(f"  {product}")
    
    # SELECT: Specific fields
    names = connector.select("products", columns=["name", "price"], limit=2)
    print(f"\n✓ First 2 product names and prices:")
    for product in names:
        print(f"  {product}")
    
    # UPDATE: Modify documents
    updated = connector.update(
        "products",
        {"stock": 10},
        {"id": 1}
    )
    print(f"\n✓ Updated {updated} documents")
    
    # DELETE: Remove documents
    deleted = connector.delete("products", {"id": 3})
    print(f"\n✓ Deleted {deleted} documents")
    
    # Final state
    remaining = connector.select("products")
    print(f"\n✓ Remaining products:")
    for product in remaining:
        print(f"  {product}")
