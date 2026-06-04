# core_errors

`core_errors` is a database-independent ERP foundation package for standard error codes, categories, severity, corrective action types, visibility, exception classes, and safe error response structures.

## Purpose

The package defines the meaning and shape of ERP errors. It supports both user-correctable and non-user-correctable errors.

For user-correctable errors, responses include a clear message and corrective action so the frontend can guide the user.

For non-user-correctable errors, responses include safe user-facing messages and flags indicating whether logging, administrator notification, or developer action is required.

## Architectural Rules

- No Django models
- No migrations
- No Django ORM access
- No database access
- No dependency on ERP business modules
- No direct dependency on `core_log`
- No direct dependency on `core_notification`
- No direct dependency on `core_audit`
- No actual logging or notification execution
- Higher-level handlers decide logging and notification using flags such as `requires_logging` and `requires_notification`
- All exception classes inherit from `ERPError`

## Basic Usage

```python
from core_errors.exceptions import ValidationERPError

raise ValidationERPError(
    "Department code is required.",
    details={"field": "dept_code"},
)
```

Convert an error to a response dictionary:

```python
from core_errors.exceptions import ConcurrencyERPError

error = ConcurrencyERPError("Record version does not match.")
payload = error.to_dict()

# payload["error"]["code"] == "ERP.DATA.CONCURRENCY_CONFLICT"
# payload["error"]["user_correctable"] == True
# payload["error"]["corrective_action_type"] == "USER_RELOAD"
```

## Non-User-Correctable Example

```python
from core_errors.exceptions import SystemERPError

error = SystemERPError("Stack trace detail stays internal.")
payload = error.to_dict()

# payload["error"]["message"] is safe for users
# payload["error"]["requires_logging"] == True
# payload["error"]["requires_notification"] == True
# payload["error"]["requires_developer_action"] == True
```

## Standard API Error Response

Every API error should use one standard wrapped shape so Flutter and other callers can display consistent messages and actions.

```json
{
  "success": false,
  "error": {
    "code": "ERP.DATA.CONCURRENCY_CONFLICT",
    "message": "This record was changed by another user.",
    "category": "CONCURRENCY",
    "severity": "WARNING",
    "user_correctable": true,
    "corrective_action": "Reload the latest record and apply your changes again.",
    "corrective_action_type": "USER_RELOAD",
    "details": {"record_id": 10},
    "requires_logging": false,
    "requires_notification": false,
    "requires_admin_action": false,
    "requires_developer_action": false,
    "visibility": "USER_SAFE",
    "trace_id": "ERR-20260603-000001"
  }
}
```

Internal technical messages are not returned to normal users. Unknown exceptions are normalized to `UnexpectedSystemError`.
## Optional DRF Handler

The optional DRF handler is isolated in `core_errors.handler`.

```python
REST_FRAMEWORK = {
    "EXCEPTION_HANDLER": "core_errors.handler.erp_exception_handler",
}
```

Importing `core_errors` does not require importing this handler.

