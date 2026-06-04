"""ERP exception hierarchy. All package exceptions inherit from ERPError."""

from .actions import CorrectiveActionType
from .categories import ErrorCategory
from .codes import ErrorCode
from .response import CorrectiveAction, ErrorResponse
from .severity import ErrorSeverity
from .visibility import ErrorVisibility


class ERPError(Exception):
    code = ErrorCode.UNKNOWN_ERROR
    category = ErrorCategory.UNKNOWN
    severity = ErrorSeverity.ERROR
    user_message = "Something went wrong. Please contact your administrator."
    visibility = ErrorVisibility.USER_SAFE
    user_correctable = False
    corrective_action_type = CorrectiveActionType.NO_USER_ACTION
    corrective_action_message = "No user action is required."
    requires_logging = True
    requires_notification = False
    requires_admin_action = False
    requires_developer_action = False

    def __init__(self, message=None, *, user_message=None, details=None, trace_id=None):
        self.message = message or self.user_message
        self.safe_user_message = user_message or self.user_message
        self.details = details or {}
        self.trace_id = trace_id
        super().__init__(self.message)

    def to_response(self):
        return ErrorResponse(
            code=self.code,
            category=self.category,
            severity=self.severity,
            message=self.message,
            user_message=self.safe_user_message,
            visibility=self.visibility,
            user_correctable=self.user_correctable,
            corrective_action=CorrectiveAction(self.corrective_action_type, self.corrective_action_message),
            requires_logging=self.requires_logging,
            requires_notification=self.requires_notification,
            requires_admin_action=self.requires_admin_action,
            requires_developer_action=self.requires_developer_action,
            details=self.details,
            trace_id=self.trace_id,
        )

    def to_dict(self):
        return self.to_response().to_dict()


class UserCorrectableERPError(ERPError):
    user_correctable = True
    requires_logging = False
    corrective_action_type = CorrectiveActionType.USER_CORRECT_INPUT
    corrective_action_message = "Correct the highlighted information and try again."


class NonUserCorrectableERPError(ERPError):
    user_correctable = False
    requires_logging = True
    corrective_action_type = CorrectiveActionType.USER_CONTACT_ADMIN
    corrective_action_message = "Contact your administrator if the problem continues."


class ValidationERPError(UserCorrectableERPError):
    code = ErrorCode.VALIDATION_ERROR
    category = ErrorCategory.VALIDATION
    severity = ErrorSeverity.WARNING
    user_message = "Please correct the information and try again."


class BusinessRuleERPError(UserCorrectableERPError):
    code = ErrorCode.BUSINESS_RULE_VIOLATION
    category = ErrorCategory.BUSINESS_RULE
    severity = ErrorSeverity.WARNING
    user_message = "This action is not allowed by the current business rule."


class PermissionDeniedERPError(NonUserCorrectableERPError):
    code = ErrorCode.PERMISSION_DENIED
    category = ErrorCategory.PERMISSION
    severity = ErrorSeverity.WARNING
    user_message = "You do not have permission to perform this action."
    corrective_action_type = CorrectiveActionType.ADMIN_REVIEW_PERMISSION
    corrective_action_message = "Ask an administrator to review your permission."
    requires_notification = False


class AuthenticationERPError(NonUserCorrectableERPError):
    code = ErrorCode.AUTHENTICATION_FAILED
    category = ErrorCategory.AUTHENTICATION
    severity = ErrorSeverity.WARNING
    user_message = "Authentication failed. Please sign in again."
    corrective_action_type = CorrectiveActionType.USER_RETRY
    corrective_action_message = "Sign in again and retry the action."


class NotFoundERPError(UserCorrectableERPError):
    code = ErrorCode.NOT_FOUND
    category = ErrorCategory.NOT_FOUND
    severity = ErrorSeverity.WARNING
    user_message = "The requested record was not found."
    corrective_action_type = CorrectiveActionType.USER_RELOAD
    corrective_action_message = "Reload the page and try again."


class DuplicateRecordERPError(UserCorrectableERPError):
    code = ErrorCode.DUPLICATE_RECORD
    category = ErrorCategory.DUPLICATE
    severity = ErrorSeverity.WARNING
    user_message = "A record with the same value already exists."


class ConcurrencyERPError(UserCorrectableERPError):
    code = ErrorCode.CONCURRENCY_CONFLICT
    category = ErrorCategory.CONCURRENCY
    severity = ErrorSeverity.WARNING
    user_message = "This record was changed by another user."
    corrective_action_type = CorrectiveActionType.USER_RELOAD
    corrective_action_message = "Reload the latest record and apply your changes again."


class LockTimeoutERPError(UserCorrectableERPError):
    code = ErrorCode.LOCK_TIMEOUT
    category = ErrorCategory.LOCKING
    severity = ErrorSeverity.WARNING
    user_message = "The record is currently busy. Please try again."
    corrective_action_type = CorrectiveActionType.USER_RETRY
    corrective_action_message = "Wait briefly and retry the action."


class ConfigurationERPError(NonUserCorrectableERPError):
    code = ErrorCode.CONFIGURATION_INVALID
    category = ErrorCategory.CONFIGURATION
    severity = ErrorSeverity.ERROR
    user_message = "System configuration is missing or invalid."
    corrective_action_type = CorrectiveActionType.ADMIN_CONFIGURE_SETUP
    corrective_action_message = "Ask an administrator to review system configuration."
    requires_admin_action = True


class IntegrationERPError(NonUserCorrectableERPError):
    code = ErrorCode.INTEGRATION_FAILURE
    category = ErrorCategory.INTEGRATION
    severity = ErrorSeverity.ERROR
    user_message = "An external service could not complete the request."
    corrective_action_type = CorrectiveActionType.ADMIN_RETRY_INTEGRATION
    corrective_action_message = "Ask an administrator to review or retry the integration."
    requires_notification = True
    requires_admin_action = True


class SystemERPError(NonUserCorrectableERPError):
    code = ErrorCode.SYSTEM_ERROR
    category = ErrorCategory.SYSTEM
    severity = ErrorSeverity.CRITICAL
    user_message = "A system error occurred. Please contact your administrator."
    visibility = ErrorVisibility.ADMIN_ONLY
    corrective_action_type = CorrectiveActionType.DEVELOPER_INVESTIGATION
    corrective_action_message = "Developer investigation is required."
    requires_notification = True
    requires_admin_action = True
    requires_developer_action = True


class UnexpectedSystemError(SystemERPError):
    code = ErrorCode.UNKNOWN_ERROR
    user_message = "An unexpected system error occurred. Please contact your administrator."

