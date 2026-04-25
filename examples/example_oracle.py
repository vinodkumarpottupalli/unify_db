"""
Example 4: Using Oracle Database with unify_db
Demonstrates CRUD operations with Oracle.
"""

from unify_db import DatabaseFactory, DatabaseConfig, DatabaseType

# Create configuration for Oracle
config = DatabaseConfig(
    db_type=DatabaseType.ORACLE,
    host="localhost",
    port=1521,
    username="your_user",
    password="your_password",
    database="ORCL",  # SID or service name
)

# Create connector using factory
connector = DatabaseFactory.create(config)

# Use context manager
with connector:
    # INSERT: Add records
    employees_data = [
        {"emp_id": 1001, "name": "Emma", "department": "IT", "salary": 75000},
        {"emp_id": 1002, "name": "Frank", "department": "HR", "salary": 60000},
        {"emp_id": 1003, "name": "Grace", "department": "IT", "salary": 80000},
    ]
    
    inserted = connector.insert("employees", employees_data)
    print(f"✓ Inserted {inserted} records")
    
    # SELECT: All records
    all_employees = connector.select("employees")
    print(f"\n✓ All employees:")
    for emp in all_employees:
        print(f"  {emp}")
    
    # SELECT: With filter (IT department)
    it_staff = connector.select("employees", where={"department": "IT"})
    print(f"\n✓ IT Department employees:")
    for emp in it_staff:
        print(f"  {emp}")
    
    # SELECT: High earners
    high_earners = connector.select(
        "employees",
        columns=["name", "salary"],
        where={"salary": 75000}
    )
    print(f"\n✓ Employees with salary >= 75000:")
    for emp in high_earners:
        print(f"  {emp}")
    
    # UPDATE: Modify salary
    updated = connector.update(
        "employees",
        {"salary": 85000},
        {"emp_id": 1003}
    )
    print(f"\n✓ Updated {updated} records")
    
    # DELETE: Remove employee
    deleted = connector.delete("employees", {"emp_id": 1002})
    print(f"\n✓ Deleted {deleted} records")
    
    # Final state
    remaining = connector.select("employees")
    print(f"\n✓ Remaining employees:")
    for emp in remaining:
        print(f"  {emp}")
