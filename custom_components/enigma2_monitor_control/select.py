"""Wybór slotu obrazu: pokazuje bieżący slot, zmiana przełącza slot.

Encja typu select może mieć kategorię config, więc siedzi na karcie
urządzenia razem z przyciskami sterowania (czujnik sensor nie może).
"""
from __future__ import annotations

import asyncio
import logging

import aiohttp
from homeassistant.components.select import SelectEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN
from .coordinator import DecoderCoordinator
from .entity import DecoderEntity

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    coordinator: DecoderCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([DecoderSlotSelect(coordinator)])


class DecoderSlotSelect(DecoderEntity, SelectEntity):
    """Slot obrazu: bieżąca wartość ze statusu, wybór = przełączenie slotu."""

    _attr_name = "Slot obrazu"
    _attr_icon = "mdi:layers-outline"
    _attr_entity_registry_enabled_default = True
    _attr_entity_category = EntityCategory.CONFIG

    def __init__(self, coordinator: DecoderCoordinator) -> None:
        super().__init__(coordinator, "image_slot")

    @property
    def available(self) -> bool:
        return bool((self.coordinator.data or {}).get("control"))

    @property
    def options(self) -> list[str]:
        slots = ((self.coordinator.data or {}).get("control") or {}).get("slots") or [1, 2]
        return [str(s) for s in slots]

    @property
    def current_option(self) -> str | None:
        slot = ((self.coordinator.data or {}).get("sensors") or {}).get("image_slot")
        return str(slot) if slot is not None else None

    async def async_select_option(self, option: str) -> None:
        if option == self.current_option:
            return
        session = async_get_clientsession(self.hass)
        url = f"http://{self.coordinator.host}:{self.coordinator.control_port}/control"
        try:
            async with asyncio.timeout(10):
                async with session.post(
                    url, params={"action": "switch_slot", "slot": option}
                ) as resp:
                    resp.raise_for_status()
        except (aiohttp.ClientError, TimeoutError) as err:
            _LOGGER.warning("Przełączenie slotu nie powiodło się: %s", err)
