"""
Unified Database Connector Package
A flexible, minimal-activity database abstraction layer for SQL, Oracle, and MongoDB.
"""

from unify_db.base import DatabaseConnector
from unify_db.factory import DatabaseFactory
from unify_db.config import DatabaseConfig
from unify_db.exceptions import (
    DatabaseConnectionError,
    DatabaseOperationError,
    DatabaseConfigError,
)

__version__ = "0.1.0"
__all__ = [
    "DatabaseConnector",
    "DatabaseFactory",
    "DatabaseConfig",
    "DatabaseConnectionError",
    "DatabaseOperationError",
    "DatabaseConfigError",
]
