"""
Example 3: Using PostgreSQL/MySQL with unify_db
Demonstrates CRUD operations with relational databases.
"""

from unify_db import DatabaseFactory, DatabaseConfig, DatabaseType

# PostgreSQL Configuration
postgres_config = DatabaseConfig(
    db_type=DatabaseType.POSTGRESQL,
    host="localhost",
    port=5432,
    username="postgres",
    password="password",
    database="myapp_db",
)

# MySQL Configuration (alternative)
# mysql_config = DatabaseConfig(
#     db_type=DatabaseType.MYSQL,
#     host="localhost",
#     port=3306,
#     username="root",
#     password="password",
#     database="myapp_db",
# )

# Create connector
connector = DatabaseFactory.create(postgres_config)

# Use context manager
with connector:
    # INSERT: Add records
    orders_data = [
        {"id": 101, "customer": "John", "amount": 150.00, "status": "pending"},
        {"id": 102, "customer": "Jane", "amount": 200.00, "status": "completed"},
        {"id": 103, "customer": "Jack", "amount": 75.50, "status": "pending"},
    ]
    
    inserted = connector.insert("orders", orders_data)
    print(f"✓ Inserted {inserted} records")
    
    # SELECT: All records
    all_orders = connector.select("orders")
    print(f"\n✓ All orders:")
    for order in all_orders:
        print(f"  {order}")
    
    # SELECT: With conditions
    pending = connector.select("orders", where={"status": "pending"})
    print(f"\n✓ Pending orders:")
    for order in pending:
        print(f"  {order}")
    
    # SELECT: Specific columns
    customers = connector.select(
        "orders",
        columns=["id", "customer"],
        limit=2,
        skip=0
    )
    print(f"\n✓ First 2 customers:")
    for record in customers:
        print(f"  {record}")
    
    # UPDATE: Modify records
    updated = connector.update(
        "orders",
        {"status": "shipped"},
        {"id": 102}
    )
    print(f"\n✓ Updated {updated} records")
    
    # DELETE: Remove records
    deleted = connector.delete("orders", {"status": "pending"})
    print(f"\n✓ Deleted {deleted} pending orders")
    
    # Final state
    remaining = connector.select("orders")
    print(f"\n✓ Remaining orders:")
    for order in remaining:
        print(f"  {order}")
