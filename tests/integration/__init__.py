# pylint: disable=unused-import

"""Tests for MS365 Mail."""

from custom_components.ms365_mail.classes import api  # noqa: F401
from custom_components.ms365_mail.diagnostics import async_get_config_entry_diagnostics  # noqa: F401
from custom_components.ms365_mail.helpers.config_entry import MS365ConfigEntry  # noqa: F401
from custom_components.ms365_mail.helpers.utils import get_tenant_id  # noqa: F401

INTEGRATION = "custom_components.ms365_mail"
