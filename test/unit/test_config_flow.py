"""Unit tests for the Additional CA config flow."""

from unittest.mock import patch

import pytest
from homeassistant import loader
from homeassistant.config_entries import (
    SOURCE_IMPORT,
    SOURCE_USER,
    ConfigEntries,
    ConfigEntryState,
)
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.setup import async_setup_component

from custom_components import additional_ca
from custom_components.additional_ca.config_flow import AdditionalCaFlow
from custom_components.additional_ca.const import CONFIG_SUBDIR, DOMAIN


@pytest.mark.asyncio
async def test_yaml_import_without_advertising_ui_setup(tmp_path):
    """Home Assistant hides UI setup but still loads an entry from YAML."""
    config = {DOMAIN: {"private_ca": "test.crt"}}
    (tmp_path / CONFIG_SUBDIR).mkdir()
    hass = HomeAssistant(str(tmp_path))
    hass.config.skip_pip = True
    loader.async_setup(hass)
    hass.config_entries = ConfigEntries(hass, config)

    try:
        integration = await loader.async_get_integration(hass, DOMAIN)
        assert not integration.config_flow

        with (
            patch.object(additional_ca, "update_ca_certificates", return_value={}),
            patch.object(additional_ca, "check_hass_ssl_context"),
        ):
            assert await async_setup_component(hass, DOMAIN, config)
            await hass.async_block_till_done()

        (entry,) = hass.config_entries.async_entries(DOMAIN)
        assert entry.source == SOURCE_IMPORT
        assert entry.state is ConfigEntryState.LOADED
        assert entry.data == config[DOMAIN]
    finally:
        await hass.async_stop(force=True)


@pytest.mark.asyncio
async def test_user_setup_directs_to_yaml():
    """Adding the integration from the UI tells users to configure it in YAML."""
    flow = AdditionalCaFlow()
    flow.context = {"source": SOURCE_USER}
    flow.handler = DOMAIN
    flow.flow_id = "test-flow"

    result = await flow.async_step_user()

    assert result["type"] == FlowResultType.ABORT
    assert result["reason"] == "yaml_only"
