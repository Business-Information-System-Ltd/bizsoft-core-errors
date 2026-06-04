"""Public exports for core_errors."""

from .actions import CorrectiveActionType
from .categories import ErrorCategory
from .codes import ErrorCode
from .exceptions import (
    AuthenticationERPError,
    BusinessRuleERPError,
    ConcurrencyERPError,
    ConfigurationERPError,
    DuplicateRecordERPError,
    ERPError,
    IntegrationERPError,
    LockTimeoutERPError,
    NonUserCorrectableERPError,
    NotFoundERPError,
    PermissionDeniedERPError,
    SystemERPError,
    UnexpectedSystemError,
    UserCorrectableERPError,
    ValidationERPError,
)
from .response import CorrectiveAction, ErrorResponse
from .severity import ErrorSeverity
from .visibility import ErrorVisibility

__all__ = [
    "AuthenticationERPError",
    "BusinessRuleERPError",
    "ConcurrencyERPError",
    "ConfigurationERPError",
    "CorrectiveAction",
    "CorrectiveActionType",
    "DuplicateRecordERPError",
    "ERPError",
    "ErrorCategory",
    "ErrorCode",
    "ErrorResponse",
    "ErrorSeverity",
    "ErrorVisibility",
    "IntegrationERPError",
    "LockTimeoutERPError",
    "NonUserCorrectableERPError",
    "NotFoundERPError",
    "PermissionDeniedERPError",
    "SystemERPError",
    "UnexpectedSystemError",
    "UserCorrectableERPError",
    "ValidationERPError",
]

