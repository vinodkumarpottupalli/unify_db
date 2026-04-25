# Dependencies & Requirements

## Core Dependencies

### SQLAlchemy (SQL Databases)
- **Purpose**: ORM and query builder for SQL databases
- **Databases**: SQLite, MySQL, PostgreSQL
- **Version**: >= 2.0
- **Install**: Included in base installation

```bash
pip install "sqlalchemy>=2.0"
```

### PyMongo (MongoDB)
- **Purpose**: Official MongoDB driver
- **Version**: >= 4.4
- **Install**: Included in base installation

```bash
pip install "pymongo>=4.4"
```

### python-oracledb (Oracle Database)
- **Purpose**: Oracle database driver
- **Version**: >= 1.3
- **Install**: Included in base installation

```bash
pip install "oracledb>=1.3"
```

## Optional Dependencies for SQL Connectors

### MySQL
```bash
pip install mysql-connector-python>=8.0
# OR
pip install PyMySQL
```

### PostgreSQL
```bash
pip install psycopg2-binary>=2.9
```

## Development Dependencies

Install with `pip install -e ".[dev]"`:

- **pytest** >= 7.0 - Testing framework
- **pytest-cov** >= 4.0 - Code coverage
- **black** >= 23.0 - Code formatter
- **flake8** >= 6.0 - Code linter
- **mypy** >= 1.0 - Type checker

## System Requirements

| Requirement | Minimum | Recommended |
|------------|---------|------------|
| Python | 3.8 | 3.10+ |
| RAM | 512 MB | 2+ GB |
| Disk | 100 MB | 500 MB |

## Database Server Versions

| Database | Minimum Version | Tested With |
|----------|-----------------|------------|
| SQLite | 3.6.0 | 3.40+ |
| MySQL | 5.7 | 8.0 |
| PostgreSQL | 10 | 14+ |
| Oracle | 11g | 19c |
| MongoDB | 4.0 | 6.0+ |

## Installation Verification

```bash
# Verify installation
python -c "from unify_db import DatabaseFactory; print('✓ OK')"

# Run tests
pytest tests/ -v

# Run demo
python main.py
```

## Troubleshooting Installation

### Issue: `ModuleNotFoundError: No module named 'sqlalchemy'`
**Solution**: 
```bash
pip install -e .
```

### Issue: PostgreSQL connection fails
**Solution**: Install psycopg2
```bash
pip install psycopg2-binary
```

### Issue: MongoDB connection fails
**Solution**: Ensure MongoDB is running
```bash
# Check if running
mongosh  # or mongo for older versions
```

### Issue: Oracle connection fails
**Solution**: Install Oracle client
```bash
# Linux/Mac
export LD_LIBRARY_PATH=/path/to/oracle/lib:$LD_LIBRARY_PATH

# Windows - should work automatically with oracledb
```

## Version Compatibility

### Python Version Support
- ✅ Python 3.8
- ✅ Python 3.9
- ✅ Python 3.10
- ✅ Python 3.11
- ✅ Python 3.12

### Package Versions
- SQLAlchemy: 2.0, 2.1
- PyMongo: 4.4, 4.5, 4.6
- python-oracledb: 1.3, 1.4+

## Docker Installation

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    postgresql-client \
    mysql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy and install package
COPY . .
RUN pip install -e .

CMD ["python", "main.py"]
```

## Dependency Tree

```
db-connector
├── sqlalchemy >= 2.0
│   └── (handles SQL connectivity)
├── pymongo >= 4.4
│   └── (handles MongoDB connectivity)
├── oracledb >= 1.3
│   └── (handles Oracle connectivity)
│
└── [dev - optional]
    ├── pytest >= 7.0
    ├── pytest-cov >= 4.0
    ├── black >= 23.0
    ├── flake8 >= 6.0
    └── mypy >= 1.0
```
