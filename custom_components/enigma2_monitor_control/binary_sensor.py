"""Czujniki binarne Enigma2 Monitor & Control."""
from __future__ import annotations

from homeassistant.components.binary_sensor import BinarySensorDeviceClass, BinarySensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import BINARY_SENSOR_DESCRIPTIONS, DOMAIN
from .entity import DecoderEntity


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        DecoderBinarySensor(coordinator, *desc)
        for desc in BINARY_SENSOR_DESCRIPTIONS
    )


class DecoderBinarySensor(DecoderEntity, BinarySensorEntity):
    def __init__(self, coordinator, key, name, unit, device_class, icon,
                 diagnostic, enabled_default) -> None:
        super().__init__(coordinator, key)
        self._attr_name = name
        self._attr_icon = icon
        self._attr_entity_registry_enabled_default = enabled_default
        if diagnostic:
            self._attr_entity_category = EntityCategory.DIAGNOSTIC
        if device_class:
            try:
                self._attr_device_class = BinarySensorDeviceClass(device_class)
            except ValueError:
                pass

    @property
    def is_on(self):
        value = (self.coordinator.data or {}).get("sensors", {}).get(self._key)
        return None if value is None else bool(value)
