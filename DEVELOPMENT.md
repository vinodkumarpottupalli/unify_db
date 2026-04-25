# Database Connector - Development Guide

## Getting Started with Development

### Installation for Development

```bash
cd unify_db
pip install -e ".[dev]"
```

This installs the package in editable mode with all development dependencies.

### Running Tests

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=unify_db --cov-report=html

# Run specific test file
pytest tests/test_db_connector.py -v

# Run specific test
pytest tests/test_db_connector.py::TestDatabaseConfig::test_sqlite_config -v
```

### Code Style

The project uses:
- **Black** for code formatting
- **Flake8** for linting
- **mypy** for type checking

```bash
# Format code
black unify_db/

# Check style
flake8 unify_db/

# Type checking
mypy unify_db/
```

## Architecture

### Core Components

1. **base.py** - Abstract `DatabaseConnector` class defining the interface
2. **config.py** - `DatabaseConfig` and `DatabaseType` for configuration
3. **factory.py** - `DatabaseFactory` for creating connector instances
4. **exceptions.py** - Custom exception classes
5. **drivers/** - Implementation of drivers for each database type

### Design Patterns

- **Abstract Base Class (ABC)** - `DatabaseConnector` defines interface
- **Factory Pattern** - `DatabaseFactory` creates appropriate connectors
- **Context Manager** - Connectors support `with` statements
- **Strategy Pattern** - Each driver implements the same interface differently

### Connector Hierarchy

```
DatabaseConnector (ABC)
├── SQLConnector (uses SQLAlchemy)
├── MongoDBConnector (uses PyMongo)
└── OracleConnector (uses oracledb)
```

## Adding a New Database Driver

### Step 1: Create Driver File

Create `unify_db/drivers/new_driver.py`:

```python
from unify_db.base import DatabaseConnector
from unify_db.config import DatabaseConfig

class NewDatabaseConnector(DatabaseConnector):
    """Connector for NewDatabase."""
    
    def __init__(self, config: DatabaseConfig):
        self.config = config
        self.connection = None
    
    def connect(self) -> None:
        # Implement connection logic
        pass
    
    def disconnect(self) -> None:
        # Implement disconnection logic
        pass
    
    # ... implement all abstract methods
```

### Step 2: Update Factory

Edit `unify_db/factory.py`:

```python
from unify_db.drivers.new_driver import NewDatabaseConnector

class DatabaseFactory:
    @staticmethod
    def create(config: DatabaseConfig) -> DatabaseConnector:
        # ... existing code ...
        elif config.db_type == DatabaseType.NEWDB:
            return NewDatabaseConnector(config)
```

### Step 3: Update Config

Edit `unify_db/config.py`:

```python
class DatabaseType(str, Enum):
    # ... existing types ...
    NEWDB = "newdb"
```

### Step 4: Add Tests

Create tests in `tests/test_db_connector.py`:

```python
def test_new_database_connector():
    config = DatabaseConfig(
        db_type=DatabaseType.NEWDB,
        # ... config parameters ...
    )
    connector = DatabaseFactory.create(config)
    assert connector is not None
```

## Adding Features

### Connection Pooling

The SQLConnector uses SQLAlchemy's QueuePool. To customize:

```python
from sqlalchemy.pool import QueuePool

engine = create_engine(
    connection_string,
    poolclass=QueuePool,
    pool_size=20,           # Number of connections to maintain
    max_overflow=30,        # Max additional connections
    pool_recycle=3600,      # Recycle connections after 1 hour
)
```

### Query Caching

Implement in your connector:

```python
from functools import lru_cache

class CachedConnector(DatabaseConnector):
    @lru_cache(maxsize=128)
    def select(self, table, where=None):
        # Cached select queries
        pass
```

### Batch Operations

```python
def batch_insert(self, table: str, data: List[Dict], batch_size: int = 1000):
    """Insert large datasets in batches."""
    for i in range(0, len(data), batch_size):
        batch = data[i:i + batch_size]
        self.insert(table, batch)
```

## Performance Optimization

### Connection Pooling

```python
# Good for production
connector = SQLConnector(config, pool_size=20, max_overflow=30)
```

### Query Optimization

```python
# Select only needed columns
results = db.select("users", columns=["id", "name"])

# Use pagination for large datasets
results = db.select("users", limit=100, skip=0)

# Use indexes on frequently queried columns
```

### Batch Operations

```python
# Batch insert instead of individual inserts
large_data = [...]  # 10,000 records
db.insert("users", large_data)  # Single operation
```

## Troubleshooting

### Connection Issues

```python
# Check if connected
if not db.is_connected():
    db.connect()

# Use context manager for automatic handling
with DatabaseFactory.create(config) as db:
    # Connection automatically managed
    pass
```

### Debug Logging

```python
import logging

logging.basicConfig(level=logging.DEBUG)
# Now see detailed logs from connectors
```

### Common Issues

| Issue | Solution |
|-------|----------|
| Connection timeout | Increase timeout parameter |
| Pool exhausted | Increase pool_size or max_overflow |
| Table not found | Ensure table name matches exactly |
| Column type mismatch | Verify data types match schema |

## Release Checklist

- [ ] Update version in `pyproject.toml`
- [ ] Update `CHANGELOG.md`
- [ ] Run all tests
- [ ] Check code style
- [ ] Update README if needed
- [ ] Create git tag
- [ ] Build package: `python -m build`
- [ ] Upload to PyPI: `python -m twine upload dist/*`

## Project Structure for Reference

```
unify_db/
├── unify_db/
│   ├── __init__.py
│   ├── base.py
│   ├── config.py
│   ├── factory.py
│   ├── exceptions.py
│   └── drivers/
│       ├── __init__.py
│       ├── sql_driver.py
│       ├── mongodb_driver.py
│       └── oracle_driver.py
├── examples/
│   ├── __init__.py
│   ├── example_sqlite.py
│   ├── example_mongodb.py
│   ├── example_postgresql.py
│   ├── example_oracle.py
│   ├── example_flask_integration.py
│   └── example_ai_agent.py
├── tests/
│   ├── __init__.py
│   └── test_db_connector.py
├── main.py
├── pyproject.toml
├── README.md
└── DEVELOPMENT.md (this file)
```

## Resources

- [SQLAlchemy Docs](https://docs.sqlalchemy.org/)
- [PyMongo Docs](https://pymongo.readthedocs.io/)
- [python-oracledb Docs](https://python-oracledb.readthedocs.io/)
- [pytest Docs](https://docs.pytest.org/)
