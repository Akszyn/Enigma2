"""Przyciski sterujące dekoderem: restart GUI, restart, przełączenie slotu."""
from __future__ import annotations

import asyncio
import logging

import aiohttp
from homeassistant.components.button import ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN
from .coordinator import DecoderCoordinator
from .entity import DecoderEntity

_LOGGER = logging.getLogger(__name__)

# klucz, nazwa, ikona, akcja, slot
BUTTONS = [
    ("restart_gui", "Restart GUI", "mdi:restart", "restart_gui", None),
    ("reboot", "Restart dekodera", "mdi:power-cycle", "reboot", None),
    ("switch_slot_1", "Przełącz na slot 1", "mdi:swap-horizontal", "switch_slot", 1),
    ("switch_slot_2", "Przełącz na slot 2", "mdi:swap-horizontal", "switch_slot", 2),
]


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    coordinator: DecoderCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        DecoderButton(coordinator, key, name, icon, action, slot)
        for key, name, icon, action, slot in BUTTONS
    )


class DecoderButton(DecoderEntity, ButtonEntity):
    """Przycisk wysyłający akcję sterującą do wtyczki na dekoderze."""

    _attr_entity_category = EntityCategory.CONFIG

    def __init__(self, coordinator, key, name, icon, action, slot) -> None:
        super().__init__(coordinator, key)
        self._attr_name = name
        self._attr_icon = icon
        self._attr_entity_registry_enabled_default = True
        self._action = action
        self._slot = slot

    @property
    def available(self) -> bool:
        return bool((self.coordinator.data or {}).get("control"))

    async def async_press(self) -> None:
        params = {"action": self._action}
        if self._slot is not None:
            params["slot"] = str(self._slot)
        session = async_get_clientsession(self.hass)
        url = f"http://{self.coordinator.host}:{self.coordinator.control_port}/control"
        try:
            async with asyncio.timeout(10):
                async with session.post(url, params=params) as resp:
                    resp.raise_for_status()
        except (aiohttp.ClientError, TimeoutError) as err:
            _LOGGER.warning("Akcja %s nie powiodła się: %s", self._action, err)
