"""Optional Django REST Framework exception handler for ERP errors.

This module intentionally imports DRF here only. Importing core_errors itself does not
require DRF or Django ORM access.
"""

from .exceptions import ERPError
from .utils import error_to_dict


def erp_exception_handler(exc, context):
    try:
        from rest_framework import status
        from rest_framework.response import Response
        from rest_framework.views import exception_handler
    except ImportError:  # pragma: no cover - used only when DRF is unavailable.
        raise exc

    if isinstance(exc, ERPError):
        http_status = _http_status_for_error(exc)
        return Response(exc.to_dict(), status=http_status)

    response = exception_handler(exc, context)
    if response is not None:
        return response

    return Response(error_to_dict(exc), status=status.HTTP_500_INTERNAL_SERVER_ERROR)


def _http_status_for_error(error):
    from rest_framework import status

    status_by_code_prefix = {
        "ERP.VALIDATION": status.HTTP_400_BAD_REQUEST,
        "ERP.BUSINESS_RULE": status.HTTP_400_BAD_REQUEST,
        "ERP.SECURITY.PERMISSION_DENIED": status.HTTP_403_FORBIDDEN,
        "ERP.SECURITY.AUTHENTICATION_FAILED": status.HTTP_401_UNAUTHORIZED,
        "ERP.RESOURCE.NOT_FOUND": status.HTTP_404_NOT_FOUND,
        "ERP.DATA.DUPLICATE_RECORD": status.HTTP_409_CONFLICT,
        "ERP.DATA.CONCURRENCY_CONFLICT": status.HTTP_409_CONFLICT,
        "ERP.DATA.LOCK_TIMEOUT": status.HTTP_409_CONFLICT,
        "ERP.CONFIGURATION": status.HTTP_500_INTERNAL_SERVER_ERROR,
        "ERP.INTEGRATION": status.HTTP_502_BAD_GATEWAY,
    }
    for prefix, http_status in status_by_code_prefix.items():
        if error.code.startswith(prefix):
            return http_status
    return status.HTTP_500_INTERNAL_SERVER_ERROR

