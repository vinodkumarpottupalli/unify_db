"""
MongoDB Database Driver
Uses PyMongo for MongoDB operations.
"""

from typing import Any, Dict, List, Optional, Tuple
from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.errors import ConnectionError, ServerSelectionTimeoutError
from bson import ObjectId
import logging

from unify_db.base import DatabaseConnector
from unify_db.config import DatabaseConfig
from unify_db.exceptions import DatabaseConnectionError, DatabaseOperationError

logger = logging.getLogger(__name__)


class MongoDBConnector(DatabaseConnector):
    """MongoDB database connector."""

    def __init__(self, config: DatabaseConfig, timeout: int = 5000):
        """
        Initialize MongoDB connector.
        
        Args:
            config: Database configuration
            timeout: Connection timeout in milliseconds
        """
        self.config = config
        self.timeout = timeout
        self.client = None
        self.db = None

    def _build_connection_string(self) -> str:
        """Build MongoDB connection string."""
        if self.config.username and self.config.password:
            return (
                f"mongodb://{self.config.username}:{self.config.password}@"
                f"{self.config.host}:{self.config.port}/{self.config.database}"
            )
        return f"mongodb://{self.config.host}:{self.config.port}/{self.config.database}"

    def connect(self) -> None:
        """Establish MongoDB connection."""
        try:
            connection_string = self._build_connection_string()
            self.client = MongoClient(
                connection_string,
                serverSelectionTimeoutMS=self.timeout,
                connectTimeoutMS=self.timeout,
            )
            
            # Test connection
            self.client.admin.command("ping")
            self.db = self.client[self.config.database]
            
            logger.info(f"Connected to MongoDB database: {self.config.database}")
        except (ConnectionError, ServerSelectionTimeoutError) as e:
            logger.error(f"Connection failed: {str(e)}")
            raise DatabaseConnectionError(f"Failed to connect to MongoDB: {str(e)}")

    def disconnect(self) -> None:
        """Close MongoDB connection."""
        if self.client:
            self.client.close()
            logger.info("MongoDB connection closed")

    def is_connected(self) -> bool:
        """Check if MongoDB is connected."""
        if not self.client:
            return False
        try:
            self.client.admin.command("ping")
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
        """Select documents from collection."""
        try:
            collection = self.db[table]
            
            # Build query
            query = where or {}
            
            # Build projection (columns)
            projection = None
            if columns:
                projection = {col: 1 for col in columns}
                projection["_id"] = 1  # Always include _id
            
            # Execute query
            cursor = collection.find(query, projection)
            
            # Apply skip and limit
            if skip:
                cursor = cursor.skip(skip)
            if limit:
                cursor = cursor.limit(limit)
            
            # Convert ObjectId to string for JSON compatibility
            results = []
            for doc in cursor:
                if "_id" in doc:
                    doc["_id"] = str(doc["_id"])
                results.append(doc)
            
            return results
        except Exception as e:
            logger.error(f"Select operation failed: {str(e)}")
            raise DatabaseOperationError(f"Select failed: {str(e)}")

    def insert(
        self,
        table: str,
        data: Dict[str, Any] | List[Dict[str, Any]],
    ) -> int:
        """Insert documents into collection."""
        try:
            collection = self.db[table]
            
            # Handle single document
            if isinstance(data, dict):
                result = collection.insert_one(data)
                logger.info(f"Inserted 1 document into {table}")
                return 1
            
            # Handle multiple documents
            result = collection.insert_many(data)
            logger.info(f"Inserted {len(data)} documents into {table}")
            return len(data)
        except Exception as e:
            logger.error(f"Insert operation failed: {str(e)}")
            raise DatabaseOperationError(f"Insert failed: {str(e)}")

    def update(
        self,
        table: str,
        data: Dict[str, Any],
        where: Dict[str, Any],
    ) -> int:
        """Update documents in collection."""
        try:
            collection = self.db[table]
            
            # Use $set operator for updating fields
            update_data = {"$set": data}
            result = collection.update_many(where, update_data)
            
            logger.info(f"Updated {result.modified_count} documents in {table}")
            return result.modified_count
        except Exception as e:
            logger.error(f"Update operation failed: {str(e)}")
            raise DatabaseOperationError(f"Update failed: {str(e)}")

    def delete(
        self,
        table: str,
        where: Dict[str, Any],
    ) -> int:
        """Delete documents from collection."""
        try:
            collection = self.db[table]
            result = collection.delete_many(where)
            
            logger.info(f"Deleted {result.deleted_count} documents from {table}")
            return result.deleted_count
        except Exception as e:
            logger.error(f"Delete operation failed: {str(e)}")
            raise DatabaseOperationError(f"Delete failed: {str(e)}")

    def execute_raw(self, query: str, params: Optional[Tuple] = None) -> Any:
        """Execute raw aggregation pipeline or command."""
        try:
            # For MongoDB, query should be a dict (aggregation pipeline stage or command)
            if not isinstance(query, dict):
                raise ValueError("MongoDB queries should be dictionaries")
            
            # Placeholder for custom aggregation
            logger.warning("Raw query execution for MongoDB requires custom implementation")
            return []
        except Exception as e:
            logger.error(f"Query execution failed: {str(e)}")
            raise DatabaseOperationError(f"Query execution failed: {str(e)}")

    def __enter__(self):
        """Context manager entry."""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.disconnect()
