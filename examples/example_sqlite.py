"""
Example 1: Using SQLite with unify_db
Demonstrates basic CRUD operations with SQLite.
"""

from unify_db import DatabaseFactory, DatabaseConfig, DatabaseType

# Create configuration
config = DatabaseConfig(
    db_type=DatabaseType.SQLITE,
    database="example.db",  # File path for SQLite
)

# Create connector using factory
connector = DatabaseFactory.create(config)

# Use context manager for automatic connection/disconnection
with connector:
    # INSERT: Add records
    users_data = [
        {"id": 1, "name": "Alice", "email": "alice@example.com"},
        {"id": 2, "name": "Bob", "email": "bob@example.com"},
        {"id": 3, "name": "Charlie", "email": "charlie@example.com"},
    ]
    
    inserted = connector.insert("users", users_data)
    print(f"✓ Inserted {inserted} records")
    
    # SELECT: Retrieve all records
    all_users = connector.select("users")
    print(f"\n✓ All users:")
    for user in all_users:
        print(f"  {user}")
    
    # SELECT: With filter
    alice = connector.select("users", where={"name": "Alice"})
    print(f"\n✓ Filtered result (name='Alice'):")
    print(f"  {alice}")
    
    # SELECT: Specific columns with pagination
    names = connector.select("users", columns=["id", "name"], limit=2)
    print(f"\n✓ First 2 users (id, name only):")
    for user in names:
        print(f"  {user}")
    
    # UPDATE: Modify records
    updated = connector.update(
        "users",
        {"email": "alice.new@example.com"},
        {"name": "Alice"}
    )
    print(f"\n✓ Updated {updated} records")
    
    # DELETE: Remove records
    deleted = connector.delete("users", {"name": "Charlie"})
    print(f"\n✓ Deleted {deleted} records")
    
    # Final state
    remaining = connector.select("users")
    print(f"\n✓ Remaining users:")
    for user in remaining:
        print(f"  {user}")
