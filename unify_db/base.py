"""
Abstract base class for database connectors.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, Tuple


class DatabaseConnector(ABC):
    """
    Abstract base class defining the interface for database connectors.
    All concrete implementations must inherit from this class.
    """

    @abstractmethod
    def connect(self) -> None:
        """
        Establish connection to the database.
        
        Raises:
            DatabaseConnectionError: If connection fails.
        """
        pass

    @abstractmethod
    def disconnect(self) -> None:
        """Close database connection."""
        pass

    @abstractmethod
    def is_connected(self) -> bool:
        """Check if database is connected."""
        pass

    @abstractmethod
    def select(
        self,
        table: str,
        columns: Optional[List[str]] = None,
        where: Optional[Dict[str, Any]] = None,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> List[Dict[str, Any]]:
        """
        Select records from a table.
        
        Args:
            table: Table name
            columns: Specific columns to retrieve (None = all)
            where: Filter conditions as dict
            limit: Maximum records to return
            skip: Number of records to skip (for pagination)
            
        Returns:
            List of records as dictionaries
            
        Raises:
            DatabaseOperationError: If operation fails.
        """
        pass

    @abstractmethod
    def insert(
        self,
        table: str,
        data: Dict[str, Any] | List[Dict[str, Any]],
    ) -> int:
        """
        Insert records into a table.
        
        Args:
            table: Table name
            data: Single record or list of records to insert
            
        Returns:
            Number of inserted records
            
        Raises:
            DatabaseOperationError: If operation fails.
        """
        pass

    @abstractmethod
    def update(
        self,
        table: str,
        data: Dict[str, Any],
        where: Dict[str, Any],
    ) -> int:
        """
        Update records in a table.
        
        Args:
            table: Table name
            data: Dictionary of fields to update
            where: Filter conditions
            
        Returns:
            Number of updated records
            
        Raises:
            DatabaseOperationError: If operation fails.
        """
        pass

    @abstractmethod
    def delete(
        self,
        table: str,
        where: Dict[str, Any],
    ) -> int:
        """
        Delete records from a table.
        
        Args:
            table: Table name
            where: Filter conditions
            
        Returns:
            Number of deleted records
            
        Raises:
            DatabaseOperationError: If operation fails.
        """
        pass

    @abstractmethod
    def execute_raw(self, query: str, params: Optional[Tuple] = None) -> Any:
        """
        Execute raw SQL/query and return results.
        
        Args:
            query: Raw query string
            params: Query parameters for parameterized queries
            
        Returns:
            Query results
            
        Raises:
            DatabaseOperationError: If operation fails.
        """
        pass

    @abstractmethod
    def __enter__(self):
        """Context manager entry."""
        pass

    @abstractmethod
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        pass
