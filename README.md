# Unified Database Connector

A flexible, minimal-activity Python package for seamless database operations across multiple database engines including SQL (SQLite, MySQL, PostgreSQL), Oracle, and MongoDB.

## Features

✅ **Unified Interface** - Single API for all database types  
✅ **Minimal Operations** - Focus on essential CRUD operations (Select, Insert, Update, Delete)  
✅ **Multiple Databases** - SQL, Oracle, MongoDB support  
✅ **Connection Pooling** - Built-in connection pooling for production readiness  
✅ **Error Handling** - Comprehensive exception handling  
✅ **Context Manager Support** - Clean resource management  
✅ **Web Application Ready** - Works with Flask, FastAPI, Django  
✅ **AI Agent Compatible** - Integrate with AI agents and frameworks  

## Installation

### From Source
```bash
cd unify_db
pip install -e .
```

### With Dependencies
```bash
# For development and testing
pip install -e ".[dev]"

# For MySQL support
pip install -e ".[mysql]"

# For PostgreSQL support
pip install -e ".[postgres]"
```

## Quick Start

### SQLite (Simple)
```python
from unify_db import DatabaseFactory, DatabaseConfig, DatabaseType

# Create configuration
config = DatabaseConfig(
    db_type=DatabaseType.SQLITE,
    database="app.db"
)

# Create connector and use
with DatabaseFactory.create(config) as db:
    # Insert
    db.insert("users", {"id": 1, "name": "Alice"})
    
    # Select
    users = db.select("users")
    
    # Update
    db.update("users", {"name": "Alicia"}, {"id": 1})
    
    # Delete
    db.delete("users", {"id": 1})
```

### PostgreSQL/MySQL
```python
config = DatabaseConfig(
    db_type=DatabaseType.POSTGRESQL,
    host="localhost",
    port=5432,
    username="user",
    password="pass",
    database="myapp"
)

with DatabaseFactory.create(config) as db:
    results = db.select("products", limit=10)
```

### MongoDB
```python
config = DatabaseConfig(
    db_type=DatabaseType.MONGODB,
    host="localhost",
    port=27017,
    database="myapp_db"
)

with DatabaseFactory.create(config) as db:
    db.insert("products", [
        {"name": "Laptop", "price": 999.99},
        {"name": "Mouse", "price": 29.99}
    ])
    
    expensive = db.select("products", where={"price": {"$gt": 100}})
```

### Oracle
```python
config = DatabaseConfig(
    db_type=DatabaseType.ORACLE,
    host="localhost",
    port=1521,
    username="user",
    password="pass",
    database="ORCL"
)

with DatabaseFactory.create(config) as db:
    employees = db.select("employees")
```

## API Reference

### DatabaseConfig

Configuration object for database connection.

```python
config = DatabaseConfig(
    db_type=DatabaseType.SQLITE,      # Database type
    database="app.db",                  # Database name/path
    host="localhost",                   # Host (optional)
    port=5432,                          # Port (optional)
    username="user",                    # Username (optional)
    password="pass",                    # Password (optional)
    extra={...}                         # Extra parameters (optional)
)
```

### DatabaseFactory

Factory for creating connector instances.

```python
# From config object
connector = DatabaseFactory.create(config)

# From dictionary
config_dict = {
    "db_type": "postgresql",
    "host": "localhost",
    "port": 5432,
    "database": "myapp"
}
connector = DatabaseFactory.create_from_dict(config_dict)
```

### DatabaseConnector Methods

#### select()
```python
results = connector.select(
    table="users",
    columns=["id", "name"],           # Optional: specific columns
    where={"status": "active"},       # Optional: filter conditions
    limit=10,                          # Optional: max records
    skip=0                             # Optional: pagination offset
)
```

#### insert()
```python
# Single record
count = connector.insert("users", {"id": 1, "name": "Alice"})

# Multiple records
count = connector.insert("users", [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"}
])
```

#### update()
```python
count = connector.update(
    table="users",
    data={"status": "inactive"},
    where={"id": 1}
)
```

#### delete()
```python
count = connector.delete(
    table="users",
    where={"status": "archived"}
)
```

#### execute_raw()
```python
# SQL databases
results = connector.execute_raw(
    "SELECT * FROM users WHERE age > ?",
    (18,)
)

# MongoDB
results = connector.execute_raw(
    {"$match": {"status": "active"}}
)
```

## Examples

### Web Application (Flask)
```python
from flask import Flask, jsonify, request
from unify_db import DatabaseFactory, DatabaseConfig, DatabaseType

app = Flask(__name__)
db = DatabaseFactory.create(DatabaseConfig(
    db_type=DatabaseType.SQLITE,
    database="app.db"
))
db.connect()

@app.route("/api/users", methods=["GET"])
def get_users():
    users = db.select("users")
    return jsonify(users)

@app.route("/api/users", methods=["POST"])
def create_user():
    count = db.insert("users", request.json)
    return jsonify({"inserted": count}), 201
```

### AI Agent
```python
class DatabaseAgent:
    def __init__(self, config):
        self.db = DatabaseFactory.create(config)
        self.db.connect()
    
    def process_query(self, intent, params):
        if intent == "select":
            return self.db.select(**params)
        elif intent == "insert":
            return self.db.insert(**params)
        elif intent == "update":
            return self.db.update(**params)
        elif intent == "delete":
            return self.db.delete(**params)
```

## Supported Databases

| Database | Type | Connection String |
|----------|------|-------------------|
| SQLite | SQL | `sqlite:///path/to/db.sqlite` |
| MySQL | SQL | `mysql+pymysql://user:pass@host:port/db` |
| PostgreSQL | SQL | `postgresql://user:pass@host:port/db` |
| Oracle | SQL | `oracle+oracledb://user:pass@host:port/db` |
| MongoDB | NoSQL | `mongodb://user:pass@host:port/db` |

## Error Handling

```python
from unify_db import (
    DatabaseConnectionError,
    DatabaseOperationError,
    DatabaseConfigError
)

try:
    with DatabaseFactory.create(config) as db:
        results = db.select("users")
except DatabaseConnectionError as e:
    print(f"Connection failed: {e}")
except DatabaseOperationError as e:
    print(f"Operation failed: {e}")
except DatabaseConfigError as e:
    print(f"Configuration error: {e}")
```

## Connection Pooling

SQL connectors include built-in connection pooling:

```python
connector = SQLConnector(
    config,
    pool_size=10,           # Base pool size
    max_overflow=20         # Max overflow connections
)
```

## Testing

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=unify_db

# Run specific test file
pytest tests/test_db_connector.py -v
```

## File Structure

```
unify_db/
├── unify_db/
│   ├── __init__.py              # Package exports
│   ├── base.py                  # Abstract base class
│   ├── config.py                # Configuration management
│   ├── factory.py               # Factory pattern
│   ├── exceptions.py            # Custom exceptions
│   └── drivers/
│       ├── __init__.py
│       ├── sql_driver.py        # SQL connector (SQLAlchemy)
│       ├── mongodb_driver.py    # MongoDB connector (PyMongo)
│       └── oracle_driver.py     # Oracle connector (oracledb)
├── examples/
│   ├── example_sqlite.py
│   ├── example_mongodb.py
│   ├── example_postgresql.py
│   ├── example_oracle.py
│   ├── example_flask_integration.py
│   └── example_ai_agent.py
├── tests/
│   └── test_db_connector.py
├── pyproject.toml
└── README.md
```

## Architecture

### System Design

```
┌─────────────────────────────────────────────────────────────┐
│                    Application Layer                         │
│   (Flask, FastAPI, Django, AI Agents, Scripts, etc.)        │
└────────────────┬────────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────────┐
│              DB Connector Package (Public API)               │
│  DatabaseFactory.create(config) → DatabaseConnector         │
└────────────────┬────────────────────────────────────────────┘
                 │
        ┌────────┴────────┬──────────────┬──────────────┐
        │                 │              │              │
┌───────▼────────┐ ┌─────▼────────┐ ┌──▼─────────┐ ┌──▼─────────┐
│  SQL Driver    │ │ MongoDB      │ │ Oracle     │ │ (Future)   │
│  (SQLConnector)│ │ Driver       │ │ Driver     │ │ Extensions │
│                │ │              │ │            │ │            │
│ Uses:          │ │ Uses:        │ │ Uses:      │ │            │
│ - SQLAlchemy   │ │ - PyMongo    │ │ - oracledb │ │            │
│ - QueuePool    │ │              │ │            │ │            │
└────────┬───────┘ └─────┬────────┘ └──┬─────────┘ └────────────┘
         │                │             │
    ┌────▼────────┬──┬────▼──────┬─┬───▼──────┐
    │SQLite│MySQL│ │PostgreSQL  │ │ │Oracle    │
    └──────┘────┘ │ └────────────┘ │ │         │
                   │          ┌────▼──────┐
                   │          │  MongoDB  │
                   │          └───────────┘
```

### Class Hierarchy

- **DatabaseConnector** (Abstract Base Class)
  - **SQLConnector** - Supports SQLite, MySQL, PostgreSQL using SQLAlchemy
  - **MongoDBConnector** - Supports MongoDB using PyMongo
  - **OracleConnector** - Supports Oracle Database using oracledb

### Design Patterns

1. **Factory Pattern** - `DatabaseFactory` creates appropriate connector based on config
2. **Abstract Base Class** - `DatabaseConnector` defines common interface
3. **Context Manager** - Automatic connection lifecycle management
4. **Connection Pooling** - QueuePool for SQL databases (configurable pool_size and max_overflow)

## Best Practices

1. **Always use context managers** for automatic connection management:
   ```python
   with DatabaseFactory.create(config) as db:
       results = db.select("users")
   ```

2. **Use connection pooling** for production applications:
   ```python
   db = SQLConnector(config, pool_size=20, max_overflow=30)
   ```

3. **Handle exceptions appropriately**:
   ```python
   try:
       db.insert("users", data)
   except DatabaseOperationError as e:
       logger.error(f"Insert failed: {e}")
   ```

4. **Parameterize queries** to prevent SQL injection:
   ```python
   # Good - uses parameterization
   db.select("users", where={"id": user_id})
   
   # Avoid - string concatenation
   db.execute_raw(f"SELECT * FROM users WHERE id = {user_id}")
   ```

5. **Use appropriate database type** for your use case:
   - SQL: Structured data, complex queries
   - MongoDB: Flexible schema, document-oriented
   - Oracle: Enterprise, complex transactions

## Roadmap

- [ ] Async/await support
- [ ] Query builder utilities
- [ ] Migration tools
- [ ] Batch operations optimization
- [ ] JSON field support
- [ ] Caching layer
- [ ] Audit logging

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Add tests for new features
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues, questions, or suggestions:
- Create an issue on GitHub
- Check existing documentation
- Review examples folder
