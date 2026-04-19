# Core module - centralized backend functionality
# Lazy loading to avoid circular imports and initialization issues

from .config import settings
from .schemas import (
    UserCreate,
    UserResponse,
    PreferenceCreate,
    PreferenceResponse,
    CompanyResponse,
    EmailResponse,
    TokenResponse,
)
from .jwt import (
    hash_password,
    verify_password,
    create_access_token,
    verify_token,
    get_current_user,
    pwd_context,
    security,
)

__all__ = [
    # Configuration
    "settings",
    # Schemas
    "UserCreate",
    "UserResponse",
    "PreferenceCreate",
    "PreferenceResponse",
    "CompanyResponse",
    "EmailResponse",
    "TokenResponse",
    # Security
    "hash_password",
    "verify_password",
    "create_access_token",
    "verify_token",
    "get_current_user",
    "pwd_context",
    "security",
]
