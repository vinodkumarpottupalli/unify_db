"""
Database configuration management.
"""

from typing import Optional, Dict, Any
from dataclasses import dataclass, field, asdict
from enum import Enum


class DatabaseType(str, Enum):
    """Supported database types."""
    SQLITE = "sqlite"
    MYSQL = "mysql"
    POSTGRESQL = "postgresql"
    ORACLE = "oracle"
    MONGODB = "mongodb"


@dataclass
class DatabaseConfig:
    """
    Database configuration container.
    
    Attributes:
        db_type: Type of database (sqlite, mysql, postgresql, oracle, mongodb)
        host: Database host address
        port: Database port
        username: Username for authentication
        password: Password for authentication
        database: Database name
        extra: Additional driver-specific parameters
    """
    db_type: DatabaseType
    database: str
    host: Optional[str] = None
    port: Optional[int] = None
    username: Optional[str] = None
    password: Optional[str] = None
    extra: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, config_dict: Dict[str, Any]) -> "DatabaseConfig":
        """Create config from dictionary."""
        db_type = config_dict.get("db_type")
        if isinstance(db_type, str):
            db_type = DatabaseType(db_type)
        
        return cls(
            db_type=db_type,
            host=config_dict.get("host"),
            port=config_dict.get("port"),
            username=config_dict.get("username"),
            password=config_dict.get("password"),
            database=config_dict.get("database"),
            extra=config_dict.get("extra", {}),
        )

    def to_dict(self) -> Dict[str, Any]:
        """Convert config to dictionary."""
        return asdict(self)

    def get_connection_string(self) -> str:
        """Generate database connection string."""
        if self.db_type == DatabaseType.SQLITE:
            return f"sqlite:///{self.database}"
        elif self.db_type == DatabaseType.MYSQL:
            return (
                f"mysql+pymysql://{self.username}:{self.password}@"
                f"{self.host}:{self.port}/{self.database}"
            )
        elif self.db_type == DatabaseType.POSTGRESQL:
            return (
                f"postgresql://{self.username}:{self.password}@"
                f"{self.host}:{self.port}/{self.database}"
            )
        elif self.db_type == DatabaseType.ORACLE:
            return (
                f"oracle+oracledb://{self.username}:{self.password}@"
                f"{self.host}:{self.port}/{self.database}"
            )
        else:
            raise ValueError(f"Unsupported database type: {self.db_type}")
