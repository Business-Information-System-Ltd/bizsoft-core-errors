import importlib
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from core_errors.actions import CorrectiveActionType
from core_errors.categories import ErrorCategory
from core_errors.codes import ErrorCode
from core_errors.exceptions import (
    ConcurrencyERPError,
    ERPError,
    IntegrationERPError,
    SystemERPError,
    UnexpectedSystemError,
    ValidationERPError,
)
from core_errors.severity import ErrorSeverity
from core_errors.utils import error_to_dict


class CoreErrorsTests(TestCase):
    def test_codes_and_choices_exist(self):
        self.assertEqual(ErrorCode.CONCURRENCY_CONFLICT, "ERP.DATA.CONCURRENCY_CONFLICT")
        self.assertIn((ErrorCategory.CONCURRENCY, "Concurrency"), ErrorCategory.CHOICES)
        self.assertIn((ErrorSeverity.CRITICAL, "Critical"), ErrorSeverity.CHOICES)
        self.assertIn((CorrectiveActionType.USER_RELOAD, "User reload"), CorrectiveActionType.CHOICES)
        self.assertIn((CorrectiveActionType.SUPERVISOR_ACTION_REQUIRED, "Supervisor action required"), CorrectiveActionType.CHOICES)

    def test_all_custom_exceptions_inherit_from_erp_error(self):
        for error_class in [ValidationERPError, ConcurrencyERPError, IntegrationERPError, SystemERPError, UnexpectedSystemError]:
            self.assertTrue(issubclass(error_class, ERPError))

    def test_user_correctable_error_response(self):
        error = ConcurrencyERPError("Version conflict.", details={"record_id": 10})
        payload = error.to_dict()
        error_data = payload["error"]

        self.assertFalse(payload["success"])
        self.assertEqual(error_data["code"], ErrorCode.CONCURRENCY_CONFLICT)
        self.assertEqual(error_data["category"], ErrorCategory.CONCURRENCY)
        self.assertTrue(error_data["user_correctable"])
        self.assertEqual(error_data["corrective_action_type"], CorrectiveActionType.USER_RELOAD)
        self.assertEqual(error_data["corrective_action"], "Reload the latest record and apply your changes again.")
        self.assertFalse(error_data["requires_notification"])
        self.assertEqual(error_data["details"], {"record_id": 10})

    def test_non_user_correctable_error_response(self):
        error = SystemERPError("Internal stack detail")
        payload = error.to_dict()
        error_data = payload["error"]

        self.assertFalse(payload["success"])
        self.assertFalse(error_data["user_correctable"])
        self.assertTrue(error_data["requires_logging"])
        self.assertTrue(error_data["requires_notification"])
        self.assertTrue(error_data["requires_admin_action"])
        self.assertTrue(error_data["requires_developer_action"])
        self.assertEqual(error_data["message"], "A system error occurred. Please contact your administrator.")
        self.assertNotIn("Internal stack detail", error_data["message"])

    def test_unknown_exception_is_converted_to_unexpected_system_error(self):
        payload = error_to_dict(RuntimeError("database password leaked"), trace_id="abc-123")
        error_data = payload["error"]

        self.assertFalse(payload["success"])
        self.assertEqual(error_data["code"], ErrorCode.UNKNOWN_ERROR)
        self.assertEqual(error_data["trace_id"], "abc-123")
        self.assertNotIn("database password leaked", error_data["message"])
        self.assertTrue(error_data["requires_developer_action"])

    def test_core_errors_import_has_no_database_access(self):
        with patch("django.db.backends.utils.CursorWrapper.execute") as execute:
            import core_errors

            importlib.reload(core_errors)

        execute.assert_not_called()

    def test_package_files_do_not_import_django_models_or_forbidden_modules(self):
        package_dir = Path(__file__).resolve().parents[1]
        forbidden = [
            "django.db.models",
            "from django.db import models",
            "core_log",
            "core_notification",
            "core_audit",
        ]
        for path in package_dir.glob("*.py"):
            source = path.read_text(encoding="utf-8")
            for token in forbidden:
                self.assertNotIn(token, source, msg=f"{path.name} contains forbidden dependency {token}")
