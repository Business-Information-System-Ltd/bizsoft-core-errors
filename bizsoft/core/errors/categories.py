"""ERP error categories."""


class ErrorCategory:
    VALIDATION = "VALIDATION"
    BUSINESS_RULE = "BUSINESS_RULE"
    BUSINESS = BUSINESS_RULE
    CONFIGURATION = "CONFIGURATION"
    PERMISSION = "PERMISSION"
    AUTHENTICATION = "AUTHENTICATION"
    SECURITY = "SECURITY"
    NOT_FOUND = "NOT_FOUND"
    DUPLICATE = "DUPLICATE"
    CONCURRENCY = "CONCURRENCY"
    LOCKING = "LOCKING"
    DATA = "DATA"
    DATABASE = "DATABASE"
    SYSTEM = "SYSTEM"
    INTEGRATION = "INTEGRATION"
    PERIOD = "PERIOD"
    POSTING = "POSTING"
    CURRENCY = "CURRENCY"
    WORKFLOW = "WORKFLOW"
    APPROVAL = "APPROVAL"
    UNKNOWN = "UNKNOWN"

    CHOICES = [
        (VALIDATION, "Validation"),
        (BUSINESS_RULE, "Business rule"),
        (CONFIGURATION, "Configuration"),
        (PERMISSION, "Permission"),
        (AUTHENTICATION, "Authentication"),
        (SECURITY, "Security"),
        (NOT_FOUND, "Not found"),
        (DUPLICATE, "Duplicate"),
        (CONCURRENCY, "Concurrency"),
        (LOCKING, "Locking"),
        (DATA, "Data"),
        (DATABASE, "Database"),
        (SYSTEM, "System"),
        (INTEGRATION, "Integration"),
        (PERIOD, "Period"),
        (POSTING, "Posting"),
        (CURRENCY, "Currency"),
        (WORKFLOW, "Workflow"),
        (APPROVAL, "Approval"),
        (UNKNOWN, "Unknown"),
    ]
    choices = CHOICES
