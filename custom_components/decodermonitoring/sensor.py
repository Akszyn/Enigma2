"""Czujniki DecoderMonitoring."""
from __future__ import annotations

from homeassistant.components.sensor import SensorDeviceClass, SensorEntity, SensorStateClass
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN, SENSOR_DESCRIPTIONS
from .entity import DecoderEntity

TEXT_KEYS = {"openatv_version", "current_channel", "current_program", "ip_address", "image_slot"}


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        DecoderSensor(coordinator, *desc) for desc in SENSOR_DESCRIPTIONS
    )


class DecoderSensor(DecoderEntity, SensorEntity):
    def __init__(self, coordinator, key, name, unit, device_class, icon,
                 diagnostic, enabled_default) -> None:
        super().__init__(coordinator, key)
        self._attr_name = name
        self._attr_icon = icon
        self._attr_native_unit_of_measurement = unit
        self._attr_entity_registry_enabled_default = enabled_default
        if key == "image_slot":
            # slot obrazu razem z przyciskami sterowania (kategoria config)
            self._attr_entity_category = EntityCategory.CONFIG
        elif diagnostic:
            self._attr_entity_category = EntityCategory.DIAGNOSTIC
        if device_class:
            try:
                self._attr_device_class = SensorDeviceClass(device_class)
            except ValueError:
                pass
        if key not in TEXT_KEYS:
            self._attr_state_class = SensorStateClass.MEASUREMENT

    @property
    def native_value(self):
        return (self.coordinator.data or {}).get("sensors", {}).get(self._key)
