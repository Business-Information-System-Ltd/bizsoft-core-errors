"""Standard ERP error response structures."""

from dataclasses import asdict, dataclass, field
from typing import Any

from .actions import CorrectiveActionType
from .categories import ErrorCategory
from .codes import ErrorCode
from .severity import ErrorSeverity
from .visibility import ErrorVisibility


@dataclass(frozen=True)
class CorrectiveAction:
    action_type: str = CorrectiveActionType.NO_USER_ACTION
    message: str = "No user action is required."

    def to_dict(self):
        return asdict(self)


@dataclass(frozen=True)
class ErrorResponse:
    code: str = ErrorCode.UNKNOWN_ERROR
    category: str = ErrorCategory.UNKNOWN
    severity: str = ErrorSeverity.ERROR
    message: str = "An unexpected error occurred."
    user_message: str = "Something went wrong. Please contact your administrator."
    visibility: str = ErrorVisibility.USER_SAFE
    user_correctable: bool = False
    corrective_action: CorrectiveAction = field(default_factory=CorrectiveAction)
    requires_logging: bool = True
    requires_notification: bool = False
    requires_admin_action: bool = False
    requires_developer_action: bool = False
    details: dict[str, Any] = field(default_factory=dict)
    trace_id: str | None = None

    def to_error_dict(self):
        return {
            "code": self.code,
            "message": self.user_message,
            "category": self.category,
            "severity": self.severity,
            "user_correctable": self.user_correctable,
            "corrective_action": self.corrective_action.message,
            "corrective_action_type": self.corrective_action.action_type,
            "details": self.details,
            "requires_logging": self.requires_logging,
            "requires_notification": self.requires_notification,
            "requires_admin_action": self.requires_admin_action,
            "requires_developer_action": self.requires_developer_action,
            "visibility": self.visibility,
            "trace_id": self.trace_id,
        }

    def to_dict(self):
        return {
            "success": False,
            "error": self.to_error_dict(),
        }

    def to_internal_dict(self):
        data = asdict(self)
        data["corrective_action"] = self.corrective_action.to_dict()
        return data
