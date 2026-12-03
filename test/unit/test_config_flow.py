"""Unit tests for the Additional CA config flow."""

import pytest
from homeassistant.config_entries import SOURCE_USER
from homeassistant.data_entry_flow import FlowResultType

from custom_components.additional_ca.config_flow import AdditionalCaFlow
from custom_components.additional_ca.const import DOMAIN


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
