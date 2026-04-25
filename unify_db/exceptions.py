"""
Custom exceptions for database connector package.
"""


class DatabaseError(Exception):
    """Base exception for database operations."""
    pass


class DatabaseConnectionError(DatabaseError):
    """Raised when connection to database fails."""
    pass


class DatabaseOperationError(DatabaseError):
    """Raised when database operation fails."""
    pass


class DatabaseConfigError(DatabaseError):
    """Raised when database configuration is invalid."""
    pass
