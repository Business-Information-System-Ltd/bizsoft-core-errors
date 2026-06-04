"""Utility functions for converting exceptions into ERP error responses."""

from .categories import ErrorCategory
from .codes import ErrorCode
from dataclasses import replace

from .exceptions import ERPError, UnexpectedSystemError
from .response import CorrectiveAction, ErrorResponse
from .severity import ErrorSeverity


def error_to_response(error, *, trace_id=None, expose_details=False):
    if isinstance(error, ERPError):
        response = error.to_response()
        if trace_id and response.trace_id is None:
            return replace(response, trace_id=trace_id)
        return response

    safe = UnexpectedSystemError(trace_id=trace_id)
    response = safe.to_response()
    details = {"exception_type": error.__class__.__name__} if expose_details else {}
    return ErrorResponse(
        code=response.code,
        category=response.category,
        severity=response.severity,
        message=str(error) if expose_details else response.message,
        user_message=response.user_message,
        visibility=response.visibility,
        user_correctable=response.user_correctable,
        corrective_action=response.corrective_action,
        requires_logging=True,
        requires_notification=True,
        requires_admin_action=True,
        requires_developer_action=True,
        details=details,
        trace_id=trace_id,
    )


def error_to_dict(error, *, trace_id=None, expose_details=False):
    return error_to_response(error, trace_id=trace_id, expose_details=expose_details).to_dict()


def make_validation_error(message, *, field=None):
    from .exceptions import ValidationERPError

    details = {"field": field} if field else {}
    return ValidationERPError(message, details=details)


def build_error_response(
    *,
    code=ErrorCode.UNKNOWN_ERROR,
    category=ErrorCategory.UNKNOWN,
    severity=ErrorSeverity.ERROR,
    message="An unexpected error occurred.",
    user_message="Something went wrong. Please contact your administrator.",
    corrective_action=None,
    **flags,
):
    return ErrorResponse(
        code=code,
        category=category,
        severity=severity,
        message=message,
        user_message=user_message,
        corrective_action=corrective_action or CorrectiveAction(),
        **flags,
    )

