"""Visibility flags for safe ERP error responses."""


class ErrorVisibility:
    USER_SAFE = "USER_SAFE"
    ADMIN_ONLY = "ADMIN_ONLY"
    DEVELOPER_ONLY = "DEVELOPER_ONLY"
    INTERNAL_ONLY = "INTERNAL_ONLY"

    CHOICES = [
        (USER_SAFE, "User safe"),
        (ADMIN_ONLY, "Administrator only"),
        (DEVELOPER_ONLY, "Developer only"),
        (INTERNAL_ONLY, "Internal only"),
    ]
    choices = CHOICES
