# pylint: disable=unused-argument,line-too-long,wrong-import-order
"""Test main autoreply sensors testing."""

from unittest.mock import patch

import pytest
from requests_mock import Mocker

from custom_components.ms365_mail.integration.utils_integration import async_clean_html
from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er

from ..helpers.mock_config_entry import MS365MockConfigEntry
from ..helpers.utils import check_entity_state, load_json
from .const_integration import URL
from .data_integration.state import BASE_AUTOREPLY
from .helpers_integration.mocks import MS365MOCKS

COORDINATOR = "custom_components.ms365_mail.integration.coordinator_integration"


@pytest.mark.parametrize(
    "base_config_entry",
    [{"enable_autoreply": True, "enable_update": True}],
    indirect=True,
)
@pytest.mark.parametrize("base_token", ["Mail.Read Mail.Send MailboxSettings.ReadWrite"], indirect=True)
async def test_get_autoreply(
    hass: HomeAssistant,
    setup_base_integration,
    base_config_entry: MS365MockConfigEntry,
    entity_registry: er.EntityRegistry,
) -> None:
    """Test get data."""
    entities = er.async_entries_for_config_entry(entity_registry, base_config_entry.entry_id)
    assert len(entities) == 2

    check_entity_state(hass, "sensor.test_autoreply", "disabled", BASE_AUTOREPLY)


@pytest.mark.parametrize(
    "base_config_entry",
    [{"enable_autoreply": True, "enable_update": True}],
    indirect=True,
)
@pytest.mark.parametrize("base_token", ["Mail.Read Mail.Send MailboxSettings.ReadWrite"], indirect=True)
async def test_autoreply_parsed_once(
    hass: HomeAssistant,
    requests_mock: Mocker,
    base_token,
    base_config_entry: MS365MockConfigEntry,
) -> None:
    """Test the HTML of an email is only parsed when the email is new or changed."""
    MS365MOCKS.standard_mocks(requests_mock)
    base_config_entry.add_to_hass(hass)

    with patch(f"{COORDINATOR}.async_clean_html", wraps=async_clean_html) as mock_clean_html:
        await hass.config_entries.async_setup(base_config_entry.entry_id)
        await hass.async_block_till_done()
        coordinator = base_config_entry.runtime_data.coordinator[1]
        check_entity_state(hass, "sensor.test_autoreply", "disabled", BASE_AUTOREPLY)
        assert mock_clean_html.call_count == 2

        # Nothing changed, nothing is parsed again
        await coordinator.async_refresh()
        await hass.async_block_till_done()
        check_entity_state(hass, "sensor.test_autoreply", "disabled", BASE_AUTOREPLY)
        assert mock_clean_html.call_count == 2

        autoreply = load_json("O365/autoreply.json")
        # A changed body is parsed again
        q = autoreply.replace("please email Bob for answers", "please email Jane for answers")
        requests_mock.get(
            URL.AUTOREPLY.value,
            text=q,
        )
        await coordinator.async_refresh()
        await hass.async_block_till_done()
        assert "Jane" in hass.states.get("sensor.test_autoreply").attributes["external_reply"]
        assert mock_clean_html.call_count == 3
