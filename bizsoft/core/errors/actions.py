"""Corrective action vocabulary for ERP errors."""


class CorrectiveActionType:
    USER_CORRECT_INPUT = "USER_CORRECT_INPUT"
    USER_RETRY = "USER_RETRY"
    USER_RELOAD = "USER_RELOAD"
    USER_CONTACT_ADMIN = "USER_CONTACT_ADMIN"
    SUPERVISOR_ACTION_REQUIRED = "SUPERVISOR_ACTION_REQUIRED"
    ADMIN_CONFIGURE_SETUP = "ADMIN_CONFIGURE_SETUP"
    ADMIN_REVIEW_PERMISSION = "ADMIN_REVIEW_PERMISSION"
    ADMIN_RETRY_INTEGRATION = "ADMIN_RETRY_INTEGRATION"
    DEVELOPER_INVESTIGATION = "DEVELOPER_INVESTIGATION"
    NO_USER_ACTION = "NO_USER_ACTION"

    CHOICES = [
        (USER_CORRECT_INPUT, "User correct input"),
        (USER_RETRY, "User retry"),
        (USER_RELOAD, "User reload"),
        (USER_CONTACT_ADMIN, "User contact administrator"),
        (SUPERVISOR_ACTION_REQUIRED, "Supervisor action required"),
        (ADMIN_CONFIGURE_SETUP, "Administrator configure setup"),
        (ADMIN_REVIEW_PERMISSION, "Administrator review permission"),
        (ADMIN_RETRY_INTEGRATION, "Administrator retry integration"),
        (DEVELOPER_INVESTIGATION, "Developer investigation"),
        (NO_USER_ACTION, "No user action"),
    ]
    choices = CHOICES
