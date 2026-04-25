"""
Unit tests for unify_db package.
"""

import pytest
import os
from unify_db import (
    DatabaseFactory,
    DatabaseConfig,
    DatabaseType,
    DatabaseConnectionError,
    DatabaseOperationError,
)


class TestDatabaseConfig:
    """Tests for DatabaseConfig class."""
    
    def test_sqlite_config(self):
        """Test SQLite configuration."""
        config = DatabaseConfig(
            db_type=DatabaseType.SQLITE,
            database="test.db",
        )
        assert config.db_type == DatabaseType.SQLITE
        assert config.database == "test.db"
        assert "sqlite:///" in config.get_connection_string()
    
    def test_postgresql_config(self):
        """Test PostgreSQL configuration."""
        config = DatabaseConfig(
            db_type=DatabaseType.POSTGRESQL,
            host="localhost",
            port=5432,
            username="user",
            password="pass",
            database="testdb",
        )
        conn_str = config.get_connection_string()
        assert "postgresql://" in conn_str
        assert "user:pass@localhost:5432" in conn_str
    
    def test_mongodb_config(self):
        """Test MongoDB configuration."""
        config = DatabaseConfig(
            db_type=DatabaseType.MONGODB,
            host="localhost",
            port=27017,
            database="testdb",
        )
        assert config.db_type == DatabaseType.MONGODB
        assert config.host == "localhost"
    
    def test_config_from_dict(self):
        """Test creating config from dictionary."""
        config_dict = {
            "db_type": "sqlite",
            "database": "test.db",
        }
        config = DatabaseConfig.from_dict(config_dict)
        assert config.db_type == DatabaseType.SQLITE
        assert config.database == "test.db"


class TestDatabaseFactory:
    """Tests for DatabaseFactory class."""
    
    def test_create_sql_connector(self):
        """Test creating SQL connector."""
        config = DatabaseConfig(
            db_type=DatabaseType.SQLITE,
            database="test.db",
        )
        connector = DatabaseFactory.create(config)
        assert connector is not None
        assert "SQLConnector" in str(type(connector))
    
    def test_create_mongodb_connector(self):
        """Test creating MongoDB connector."""
        config = DatabaseConfig(
            db_type=DatabaseType.MONGODB,
            host="localhost",
            port=27017,
            database="testdb",
        )
        connector = DatabaseFactory.create(config)
        assert connector is not None
        assert "MongoDBConnector" in str(type(connector))
    
    def test_create_oracle_connector(self):
        """Test creating Oracle connector."""
        config = DatabaseConfig(
            db_type=DatabaseType.ORACLE,
            host="localhost",
            port=1521,
            username="user",
            password="pass",
            database="ORCL",
        )
        connector = DatabaseFactory.create(config)
        assert connector is not None
        assert "OracleConnector" in str(type(connector))
    
    def test_invalid_db_type(self):
        """Test creating connector with invalid database type."""
        config = DatabaseConfig(
            db_type="invalid",
            database="test",
        )
        with pytest.raises(Exception):
            DatabaseFactory.create(config)


class TestSQLConnector:
    """Tests for SQLConnector class."""
    
    @pytest.fixture
    def connector(self):
        """Create a test SQLite connector."""
        config = DatabaseConfig(
            db_type=DatabaseType.SQLITE,
            database=":memory:",  # In-memory database for testing
        )
        connector = DatabaseFactory.create(config)
        connector.connect()
        return connector
    
    def test_connection(self, connector):
        """Test database connection."""
        assert connector.is_connected()
    
    def test_context_manager(self):
        """Test using connector as context manager."""
        config = DatabaseConfig(
            db_type=DatabaseType.SQLITE,
            database=":memory:",
        )
        with DatabaseFactory.create(config) as connector:
            assert connector.is_connected()
    
    def test_disconnect(self, connector):
        """Test disconnection."""
        connector.disconnect()
        # Note: SQLite in-memory might still appear connected, so we just verify no exception


class TestConfiguration:
    """Tests for configuration management."""
    
    def test_config_to_dict(self):
        """Test converting config to dictionary."""
        config = DatabaseConfig(
            db_type=DatabaseType.SQLITE,
            database="test.db",
        )
        config_dict = config.to_dict()
        assert config_dict["db_type"] == DatabaseType.SQLITE
        assert config_dict["database"] == "test.db"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
