"""
BizSoft ERP - Core Errors
Company: Business Information Systems Limited
Owner: BizSoft
Version: v1.0
Purpose: Defines standard ERP error vocabulary and response structures.

Rule:
Errors define technical failure vocabulary and safe response structure.
Logging, notification, audit, and recovery execution belong to higher layers.
"""


class ErrorCode:
    VALIDATION_ERROR = "ERP.VALIDATION.ERROR"
    BUSINESS_RULE_VIOLATION = "ERP.BUSINESS_RULE.VIOLATION"
    PERMISSION_DENIED = "ERP.SECURITY.PERMISSION_DENIED"
    AUTHENTICATION_FAILED = "ERP.SECURITY.AUTHENTICATION_FAILED"
    NOT_FOUND = "ERP.RESOURCE.NOT_FOUND"
    DUPLICATE_RECORD = "ERP.DATA.DUPLICATE_RECORD"
    CONCURRENCY_CONFLICT = "ERP.DATA.CONCURRENCY_CONFLICT"
    LOCK_TIMEOUT = "ERP.DATA.LOCK_TIMEOUT"
    CONFIGURATION_MISSING = "ERP.CONFIGURATION.MISSING"
    CONFIGURATION_INVALID = "ERP.CONFIGURATION.INVALID"
    INTEGRATION_FAILURE = "ERP.INTEGRATION.FAILURE"
    EXTERNAL_SERVICE_UNAVAILABLE = "ERP.INTEGRATION.SERVICE_UNAVAILABLE"
    DATABASE_ERROR = "ERP.SYSTEM.DATABASE_ERROR"
    SYSTEM_ERROR = "ERP.SYSTEM.ERROR"
    UNKNOWN_ERROR = "ERP.SYSTEM.UNKNOWN_ERROR"

    CHOICES = [
        (VALIDATION_ERROR, "Validation error"),
        (BUSINESS_RULE_VIOLATION, "Business rule violation"),
        (PERMISSION_DENIED, "Permission denied"),
        (AUTHENTICATION_FAILED, "Authentication failed"),
        (NOT_FOUND, "Not found"),
        (DUPLICATE_RECORD, "Duplicate record"),
        (CONCURRENCY_CONFLICT, "Concurrency conflict"),
        (LOCK_TIMEOUT, "Lock timeout"),
        (CONFIGURATION_MISSING, "Configuration missing"),
        (CONFIGURATION_INVALID, "Configuration invalid"),
        (INTEGRATION_FAILURE, "Integration failure"),
        (EXTERNAL_SERVICE_UNAVAILABLE, "External service unavailable"),
        (DATABASE_ERROR, "Database error"),
        (SYSTEM_ERROR, "System error"),
        (UNKNOWN_ERROR, "Unknown error"),
    ]
    choices = CHOICES
