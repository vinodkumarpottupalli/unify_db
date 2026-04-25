"""
Database connector factory for creating appropriate driver instances.
"""

from unify_db.config import DatabaseConfig, DatabaseType
from unify_db.drivers.sql_driver import SQLConnector
from unify_db.drivers.mongodb_driver import MongoDBConnector
from unify_db.drivers.oracle_driver import OracleConnector
from unify_db.base import DatabaseConnector
from unify_db.exceptions import DatabaseConfigError


class DatabaseFactory:
    """Factory class for creating database connectors."""

    @staticmethod
    def create(config: DatabaseConfig) -> DatabaseConnector:
        """
        Create a database connector based on configuration.
        
        Args:
            config: Database configuration
            
        Returns:
            Appropriate DatabaseConnector instance
            
        Raises:
            DatabaseConfigError: If database type is not supported
        """
        if config.db_type in [DatabaseType.SQLITE, DatabaseType.MYSQL, DatabaseType.POSTGRESQL]:
            return SQLConnector(config)
        elif config.db_type == DatabaseType.MONGODB:
            return MongoDBConnector(config)
        elif config.db_type == DatabaseType.ORACLE:
            return OracleConnector(config)
        else:
            raise DatabaseConfigError(f"Unsupported database type: {config.db_type}")

    @staticmethod
    def create_from_dict(config_dict: dict) -> DatabaseConnector:
        """
        Create a database connector from dictionary configuration.
        
        Args:
            config_dict: Configuration dictionary
            
        Returns:
            Appropriate DatabaseConnector instance
        """
        config = DatabaseConfig.from_dict(config_dict)
        return DatabaseFactory.create(config)
