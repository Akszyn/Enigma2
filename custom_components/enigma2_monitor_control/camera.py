"""Kamera: obraz bieżącego kanału dekodera (stream Enigma2, port 8001)."""
from __future__ import annotations

from homeassistant.components.camera import Camera, CameraEntityFeature
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DEFAULT_CONTROL_PORT, DOMAIN
from .coordinator import DecoderCoordinator
from .entity import DecoderEntity


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    coordinator: DecoderCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([DecoderCamera(coordinator)])


class DecoderCamera(DecoderEntity, Camera):
    """Podgląd bieżącego kanału; zrzut ekranu z OpenWebif (/grab)."""

    _attr_name = "Obraz dekodera"
    _attr_icon = "mdi:television-play"
    _attr_entity_registry_enabled_default = True

    def __init__(self, coordinator: DecoderCoordinator) -> None:
        DecoderEntity.__init__(self, coordinator, "camera")
        Camera.__init__(self)

    @property
    def available(self) -> bool:
        return bool((self.coordinator.data or {}).get("control"))

    @property
    def _control(self) -> dict:
        return (self.coordinator.data or {}).get("control") or {}

    @property
    def supported_features(self) -> CameraEntityFeature:
        # tryb "snapshot" ustawiony w GUI wtyczki DecoderControl: tylko zdjęcia
        if self._control.get("stream_mode") == "snapshot":
            return CameraEntityFeature(0)
        return CameraEntityFeature.STREAM

    @property
    def _service_ref(self) -> str | None:
        return (((self.coordinator.data or {}).get("control") or {}).get("stream") or {}).get("service_ref")

    async def stream_source(self) -> str | None:
        if self._control.get("stream_mode") == "snapshot":
            return None
        stream_path = self._control.get("stream_path")
        if stream_path:
            path = str(stream_path)
            if not path.startswith("/"):
                path = "/" + path
            port = (
                self._control.get("control_port")
                or self._control.get("port")
                or getattr(self.coordinator, "control_port", None)
                or DEFAULT_CONTROL_PORT
            )
            return f"http://{self.coordinator.host}:{port}{path}"
        sref = self._service_ref
        if not sref:
            return None
        port = self._control.get("stream_port") or 8001
        params = self._control.get("stream_params") or ""
        return f"http://{self.coordinator.host}:{port}/{sref}{params}"

    async def async_camera_image(
        self, width: int | None = None, height: int | None = None
    ) -> bytes | None:
        from homeassistant.helpers.aiohttp_client import async_get_clientsession

        session = async_get_clientsession(self.hass)
        try:
            async with session.get(
                f"http://{self.coordinator.host}/grab?format=jpg",
                timeout=10,
            ) as resp:
                if resp.status != 200:
                    return None
                return await resp.read()
        except Exception:
            return None
