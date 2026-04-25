# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-04-25

### Added

#### Core Features
- Unified `DatabaseConnector` abstract base class for consistent interface across databases
- Factory pattern for automatic driver selection via `DatabaseFactory`
- Configuration management with `DatabaseConfig` and `DatabaseType` enums

#### Database Drivers
- **SQL Driver** (`SQLConnector`): Support for SQLite, MySQL, and PostgreSQL
  - Built on SQLAlchemy 2.0+
  - Connection pooling with QueuePool
  - Parameterized queries for SQL injection prevention
- **MongoDB Driver** (`MongoDBConnector`): Full NoSQL support
  - PyMongo integration
  - Document-based operations
  - Flexible query support
- **Oracle Driver** (`OracleConnector`): Enterprise database support
  - python-oracledb integration
  - Cursor-based operations
  - ACID transaction support

#### CRUD Operations
- `select()` - Query records with filtering, pagination, and column selection
- `insert()` - Insert single or batch records
- `update()` - Update records with conditions
- `delete()` - Delete records with conditions
- `execute_raw()` - Execute raw queries with parameterization

#### Features
- Context manager support (`with` statement)
- Comprehensive error handling (3 custom exceptions)
- Connection validation and status checking
- Logging support
- Pagination support (limit, skip/offset)
- Column selection
- Batch operations

#### Documentation
- Complete API documentation (README.md)
- Quick start guide (QUICKSTART.md)
- Development guide (DEVELOPMENT.md)
- Architecture documentation (ARCHITECTURE.md)
- Dependencies reference (DEPENDENCIES.md)
- Project summary (SUMMARY.md)
- File manifest (MANIFEST.md)

#### Examples
- SQLite example with in-memory database
- MongoDB example with collection operations
- PostgreSQL example with relational queries
- Oracle example with enterprise features
- Flask web application integration example
- AI agent integration example

#### Tests
- Unit test suite with pytest
- Configuration tests
- Factory pattern tests
- Connector instantiation tests

### Infrastructure
- pyproject.toml with proper metadata
- MIT License
- Build system configuration
- Development dependencies
- Optional dependency groups (mysql, postgres)

### Documentation Files
- README.md - Complete API reference
- QUICKSTART.md - 5-minute getting started
- DEVELOPMENT.md - Contributing guide
- ARCHITECTURE.md - System design
- DEPENDENCIES.md - Requirements info
- SUMMARY.md - Project overview
- MANIFEST.md - File reference
- CHANGELOG.md - This file
- LICENSE - MIT license

## [Unreleased]

### Planned Features
- Async/await support for non-blocking operations
- Query builder utilities
- Migration tools and schema management
- Advanced caching layer
- Batch operation optimization
- JSON field support
- Audit logging
- Connection pooling for MongoDB and Oracle
- Additional database support (Cassandra, DynamoDB, etc.)
- Performance profiling utilities
- Query optimization suggestions

### Known Limitations
- MongoDB `execute_raw()` requires custom implementation
- No built-in async support (v0.1.0)
- No query caching (v0.1.0)
- Limited to basic CRUD operations (as designed)

---

**Note**: This is the initial release. The API may change as we gather user feedback.
For version history and releases, see [Releases](https://github.com/yourusername/unify-db/releases).
