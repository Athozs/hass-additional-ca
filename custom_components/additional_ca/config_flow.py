"""Internal YAML import flow, not advertised for UI setup in the manifest."""

from typing import Any

from homeassistant import config_entries

from .const import DOMAIN


class AdditionalCaFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1
    MINOR_VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> config_entries.ConfigFlowResult:
        """Tell users to configure the integration in YAML."""
        return self.async_abort(reason="yaml_only")

    async def async_step_import(self, import_config):
        """Import existing YAML config."""
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")

        return self.async_create_entry(title="Additional CA", data=import_config or {})
