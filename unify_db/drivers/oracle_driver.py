"""
Oracle Database Driver
Uses oracledb (python-oracledb) for Oracle operations.
"""

from typing import Any, Dict, List, Optional, Tuple
import oracledb
import logging

from unify_db.base import DatabaseConnector
from unify_db.config import DatabaseConfig
from unify_db.exceptions import DatabaseConnectionError, DatabaseOperationError

logger = logging.getLogger(__name__)


class OracleConnector(DatabaseConnector):
    """Oracle database connector."""

    def __init__(self, config: DatabaseConfig):
        """
        Initialize Oracle connector.
        
        Args:
            config: Database configuration
        """
        self.config = config
        self.connection = None
        
        # Configure thick mode if needed (optional)
        # oracledb.init_oracle_client(lib_dir="/path/to/oracle/lib")

    def connect(self) -> None:
        """Establish Oracle connection."""
        try:
            # Build connection string
            dsn = f"{self.config.host}:{self.config.port}/{self.config.database}"
            
            self.connection = oracledb.connect(
                user=self.config.username,
                password=self.config.password,
                dsn=dsn,
            )
            
            logger.info(f"Connected to Oracle database: {self.config.database}")
        except oracledb.DatabaseError as e:
            logger.error(f"Connection failed: {str(e)}")
            raise DatabaseConnectionError(f"Failed to connect to Oracle: {str(e)}")

    def disconnect(self) -> None:
        """Close Oracle connection."""
        if self.connection:
            self.connection.close()
            logger.info("Oracle connection closed")

    def is_connected(self) -> bool:
        """Check if Oracle is connected."""
        if not self.connection:
            return False
        try:
            cursor = self.connection.cursor()
            cursor.execute("SELECT 1 FROM DUAL")
            cursor.close()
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
            cursor = self.connection.cursor()
            
            # Build query
            if columns:
                cols = ", ".join(columns)
            else:
                cols = "*"
            
            query = f"SELECT {cols} FROM {table}"
            params = []
            
            # Build WHERE clause
            if where:
                conditions = []
                for key, value in where.items():
                    conditions.append(f"{key} = :{len(params) + 1}")
                    params.append(value)
                query += " WHERE " + " AND ".join(conditions)
            
            # Add OFFSET and FETCH for pagination
            if skip or limit:
                query += " OFFSET " + str(skip or 0) + " ROWS"
                if limit:
                    query += " FETCH NEXT " + str(limit) + " ROWS ONLY"
            
            # Execute query
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            # Get column names
            col_names = [desc[0] for desc in cursor.description]
            
            # Fetch results
            rows = cursor.fetchall()
            results = [dict(zip(col_names, row)) for row in rows]
            
            cursor.close()
            return results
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
            cursor = self.connection.cursor()
            
            # Handle single record
            if isinstance(data, dict):
                data = [data]
            
            # Build insert query
            if not data:
                return 0
            
            columns = list(data[0].keys())
            cols_str = ", ".join(columns)
            placeholders = ", ".join([f":{i+1}" for i in range(len(columns))])
            query = f"INSERT INTO {table} ({cols_str}) VALUES ({placeholders})"
            
            # Insert records
            for record in data:
                values = [record[col] for col in columns]
                cursor.execute(query, values)
            
            self.connection.commit()
            logger.info(f"Inserted {len(data)} records into {table}")
            cursor.close()
            return len(data)
        except Exception as e:
            self.connection.rollback()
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
            cursor = self.connection.cursor()
            
            # Build update query
            set_clause = ", ".join([f"{key} = :{i+1}" for i, key in enumerate(data.keys())])
            query = f"UPDATE {table} SET {set_clause}"
            
            # Build WHERE clause
            params = list(data.values())
            if where:
                conditions = []
                for key, value in where.items():
                    conditions.append(f"{key} = :{len(params) + 1}")
                    params.append(value)
                query += " WHERE " + " AND ".join(conditions)
            
            cursor.execute(query, params)
            self.connection.commit()
            
            rowcount = cursor.rowcount
            logger.info(f"Updated {rowcount} records in {table}")
            cursor.close()
            return rowcount
        except Exception as e:
            self.connection.rollback()
            logger.error(f"Update operation failed: {str(e)}")
            raise DatabaseOperationError(f"Update failed: {str(e)}")

    def delete(
        self,
        table: str,
        where: Dict[str, Any],
    ) -> int:
        """Delete records from table."""
        try:
            cursor = self.connection.cursor()
            
            # Build delete query
            query = f"DELETE FROM {table}"
            params = []
            
            if where:
                conditions = []
                for key, value in where.items():
                    conditions.append(f"{key} = :{len(params) + 1}")
                    params.append(value)
                query += " WHERE " + " AND ".join(conditions)
            
            cursor.execute(query, params)
            self.connection.commit()
            
            rowcount = cursor.rowcount
            logger.info(f"Deleted {rowcount} records from {table}")
            cursor.close()
            return rowcount
        except Exception as e:
            self.connection.rollback()
            logger.error(f"Delete operation failed: {str(e)}")
            raise DatabaseOperationError(f"Delete failed: {str(e)}")

    def execute_raw(self, query: str, params: Optional[Tuple] = None) -> Any:
        """Execute raw SQL query."""
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, params or ())
            
            # Check if query returns rows
            if cursor.description:
                col_names = [desc[0] for desc in cursor.description]
                rows = cursor.fetchall()
                results = [dict(zip(col_names, row)) for row in rows]
                cursor.close()
                return results
            else:
                self.connection.commit()
                rowcount = cursor.rowcount
                cursor.close()
                return rowcount
        except Exception as e:
            self.connection.rollback()
            logger.error(f"Query execution failed: {str(e)}")
            raise DatabaseOperationError(f"Query execution failed: {str(e)}")

    def __enter__(self):
        """Context manager entry."""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.disconnect()
