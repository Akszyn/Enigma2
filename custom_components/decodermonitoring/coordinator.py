"""Pobieranie odczytów z dekodera (JSON po HTTP, sieć lokalna)."""
from __future__ import annotations

import asyncio
from datetime import timedelta
import logging

import aiohttp

from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DEFAULT_CONTROL_PORT, DEFAULT_SCAN_INTERVAL, DOMAIN

_LOGGER = logging.getLogger(__name__)


class DecoderCoordinator(DataUpdateCoordinator):
    """Co minutę pobiera /status.json z DecoderMonitoring na dekoderze."""

    def __init__(self, hass: HomeAssistant, host: str, port: int) -> None:
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=DEFAULT_SCAN_INTERVAL),
        )
        self.host = host
        self.port = port
        self.control_port = DEFAULT_CONTROL_PORT
        self.url = f"http://{host}:{port}/status.json"

    async def _async_update_data(self) -> dict:
        session = async_get_clientsession(self.hass)
        try:
            async with asyncio.timeout(10):
                async with session.get(self.url) as resp:
                    resp.raise_for_status()
                    data = await resp.json()
            # DecoderControl jest opcjonalny: brak wtyczki = brak przycisków/kamery
            try:
                async with asyncio.timeout(5):
                    async with session.get(
                        f"http://{self.host}:{self.control_port}/status.json"
                    ) as resp:
                        if resp.status == 200:
                            data["control"] = await resp.json()
            except (aiohttp.ClientError, TimeoutError):
                pass
            return data
        except (aiohttp.ClientError, TimeoutError) as err:
            raise UpdateFailed(f"Brak połączenia z dekoderem: {err}") from err
