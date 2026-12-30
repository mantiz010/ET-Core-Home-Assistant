from __future__ import annotations

import re

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.helpers.selector import TextSelector, TextSelectorConfig, TextSelectorType

from .const import CONF_PORT, CONF_PSK_HEX, DOMAIN, PORT


def _schema(psk: str, port: int) -> vol.Schema:
    return vol.Schema({
        # A default would restore the previous key when the field is cleared.
        vol.Optional(CONF_PSK_HEX, description={"suggested_value": psk}): TextSelector(
            TextSelectorConfig(type=TextSelectorType.PASSWORD)
        ),
        vol.Required(CONF_PORT, default=port): vol.All(vol.Coerce(int), vol.Range(min=1024, max=65535)),
    })


def _validate(user_input: dict) -> tuple[dict, dict[str, str]]:
    entered = user_input.get(CONF_PSK_HEX) or ""
    psk = entered.strip()
    # Only omission or an empty field may disable encryption.
    if entered and not re.fullmatch(r"[0-9a-fA-F]{64}", psk):
        return {}, {CONF_PSK_HEX: "invalid_psk"}
    return {CONF_PSK_HEX: psk.lower(), CONF_PORT: int(user_input.get(CONF_PORT) or PORT)}, {}


class EtCoreConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors: dict[str, str] = {}
        if user_input is not None:
            data, errors = _validate(user_input)
            if not errors:
                return self.async_create_entry(title="ET-Core", data=data)
        return self.async_show_form(step_id="user", data_schema=_schema("", PORT), errors=errors)

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return EtCoreOptionsFlow()


class EtCoreOptionsFlow(config_entries.OptionsFlow):
    """Change the key or port without removing the integration (it reloads)."""

    async def async_step_init(self, user_input=None):
        current = {**self.config_entry.data, **self.config_entry.options}
        errors: dict[str, str] = {}
        if user_input is not None:
            data, errors = _validate(user_input)
            if not errors:
                return self.async_create_entry(title="", data=data)
        return self.async_show_form(
            step_id="init",
            data_schema=_schema(str(current.get(CONF_PSK_HEX) or ""), int(current.get(CONF_PORT) or PORT)),
            errors=errors,
        )
