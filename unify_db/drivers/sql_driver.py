"""
SQL Database Driver (SQLite, MySQL, PostgreSQL)
Uses SQLAlchemy for ORM/query building.
"""

from typing import Any, Dict, List, Optional, Tuple
from contextlib import contextmanager
from sqlalchemy import (
    create_engine,
    text,
    inspect,
    MetaData,
    Table,
    select,
    insert,
    update,
    delete,
)
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import QueuePool
import logging

from unify_db.base import DatabaseConnector
from unify_db.config import DatabaseConfig
from unify_db.exceptions import DatabaseConnectionError, DatabaseOperationError

logger = logging.getLogger(__name__)


class SQLConnector(DatabaseConnector):
    """SQL database connector for SQLite, MySQL, PostgreSQL."""

    def __init__(self, config: DatabaseConfig, pool_size: int = 10, max_overflow: int = 20):
        """
        Initialize SQL connector.
        
        Args:
            config: Database configuration
            pool_size: Connection pool size
            max_overflow: Maximum overflow connections
        """
        self.config = config
        self.pool_size = pool_size
        self.max_overflow = max_overflow
        self.engine = None
        self.session_factory = None
        self._metadata = None

    def connect(self) -> None:
        """Establish database connection with connection pooling."""
        try:
            connection_string = self.config.get_connection_string()
            
            # Use QueuePool for better connection management
            self.engine = create_engine(
                connection_string,
                poolclass=QueuePool,
                pool_size=self.pool_size,
                max_overflow=self.max_overflow,
                echo=False,
                connect_args={"check_same_thread": False} if "sqlite" in connection_string else {},
            )
            
            self.session_factory = sessionmaker(bind=self.engine)
            self._metadata = MetaData()
            self._metadata.reflect(bind=self.engine)
            
            # Test connection
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            
            logger.info(f"Connected to {self.config.db_type} database")
        except Exception as e:
            logger.error(f"Connection failed: {str(e)}")
            raise DatabaseConnectionError(f"Failed to connect to database: {str(e)}")

    def disconnect(self) -> None:
        """Close database connection."""
        if self.engine:
            self.engine.dispose()
            logger.info("Database connection closed")

    def is_connected(self) -> bool:
        """Check if database is connected."""
        if not self.engine:
            return False
        try:
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            return True
        except Exception:
            return False

    def select(
        self,
        table: str,
        columns: Optional[List[str]] = None,
        where: Optional[Dict[str, Any]] = None,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> List[Dict[str, Any]]:
        """Select records from table."""
        try:
            session = self.session_factory()
            try:
                # Get table metadata
                table_obj = Table(table, self._metadata, autoload_with=self.engine)
                
                # Build query
                query = select(table_obj)
                
                # Apply where conditions
                if where:
                    for key, value in where.items():
                        if hasattr(table_obj.c, key):
                            query = query.where(getattr(table_obj.c, key) == value)
                
                # Apply limit and skip
                if skip:
                    query = query.offset(skip)
                if limit:
                    query = query.limit(limit)
                
                # Execute query
                result = session.execute(query).fetchall()
                
                # Convert rows to dictionaries
                if columns:
                    return [
                        {col: row[col] for col in columns if col in row._mapping}
                        for row in result
                    ]
                return [dict(row._mapping) for row in result]
            finally:
                session.close()
        except Exception as e:
            logger.error(f"Select operation failed: {str(e)}")
            raise DatabaseOperationError(f"Select failed: {str(e)}")

    def insert(
        self,
        table: str,
        data: Dict[str, Any] | List[Dict[str, Any]],
    ) -> int:
        """Insert records into table."""
        try:
            session = self.session_factory()
            try:
                table_obj = Table(table, self._metadata, autoload_with=self.engine)
                
                # Handle single record
                if isinstance(data, dict):
                    data = [data]
                
                # Insert records
                stmt = insert(table_obj).values(data)
                result = session.execute(stmt)
                session.commit()
                
                logger.info(f"Inserted {len(data)} records into {table}")
                return len(data)
            finally:
                session.close()
        except Exception as e:
            logger.error(f"Insert operation failed: {str(e)}")
            raise DatabaseOperationError(f"Insert failed: {str(e)}")

    def update(
        self,
        table: str,
        data: Dict[str, Any],
        where: Dict[str, Any],
    ) -> int:
        """Update records in table."""
        try:
            session = self.session_factory()
            try:
                table_obj = Table(table, self._metadata, autoload_with=self.engine)
                
                # Build update query
                stmt = update(table_obj).values(**data)
                
                # Apply where conditions
                for key, value in where.items():
                    if hasattr(table_obj.c, key):
                        stmt = stmt.where(getattr(table_obj.c, key) == value)
                
                result = session.execute(stmt)
                session.commit()
                
                logger.info(f"Updated {result.rowcount} records in {table}")
                return result.rowcount
            finally:
                session.close()
        except Exception as e:
            logger.error(f"Update operation failed: {str(e)}")
            raise DatabaseOperationError(f"Update failed: {str(e)}")

    def delete(
        self,
        table: str,
        where: Dict[str, Any],
    ) -> int:
        """Delete records from table."""
        try:
            session = self.session_factory()
            try:
                table_obj = Table(table, self._metadata, autoload_with=self.engine)
                
                # Build delete query
                stmt = delete(table_obj)
                
                # Apply where conditions
                for key, value in where.items():
                    if hasattr(table_obj.c, key):
                        stmt = stmt.where(getattr(table_obj.c, key) == value)
                
                result = session.execute(stmt)
                session.commit()
                
                logger.info(f"Deleted {result.rowcount} records from {table}")
                return result.rowcount
            finally:
                session.close()
        except Exception as e:
            logger.error(f"Delete operation failed: {str(e)}")
            raise DatabaseOperationError(f"Delete failed: {str(e)}")

    def execute_raw(self, query: str, params: Optional[Tuple] = None) -> Any:
        """Execute raw SQL query."""
        try:
            session = self.session_factory()
            try:
                result = session.execute(text(query), params or {})
                session.commit()
                return result.fetchall() if result.returns_rows else result.rowcount
            finally:
                session.close()
        except Exception as e:
            logger.error(f"Raw query execution failed: {str(e)}")
            raise DatabaseOperationError(f"Query execution failed: {str(e)}")

    def __enter__(self):
        """Context manager entry."""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.disconnect()
