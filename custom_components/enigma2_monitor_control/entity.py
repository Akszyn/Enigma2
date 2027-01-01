"""Wspólna baza encji Enigma2 Monitor & Control."""
from __future__ import annotations

from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import DecoderCoordinator


class DecoderEntity(CoordinatorEntity[DecoderCoordinator]):
    """Encja urządzenia dekodera; unikalne ID = host + klucz czujnika."""

    _attr_has_entity_name = True

    def __init__(self, coordinator: DecoderCoordinator, key: str) -> None:
        super().__init__(coordinator)
        self._key = key
        self._attr_unique_id = f"{coordinator.host}_{key}"

    @property
    def device_info(self) -> DeviceInfo:
        device = (self.coordinator.data or {}).get("device", {})
        return DeviceInfo(
            identifiers={(DOMAIN, self.coordinator.host), ("mqtt", "dekoder_octagon_sf8008")},
            name=device.get("name", "Dekoder Enigma2"),
            manufacturer=device.get("manufacturer"),
            model=device.get("model"),
            sw_version=(self.coordinator.data or {})
            .get("sensors", {})
            .get("openatv_version"),
        )

    @property
    def available(self) -> bool:
        data = self.coordinator.data or {}
        # slot obrazu: dostępny zawsze, gdy dekoder odpowiada (wartość może
        # chwilowo brakować w statusie, wtedy pokazuje "nieznany")
        if self._key == "image_slot":
            return super().available
        return super().available and self._key in data.get("sensors", {})
