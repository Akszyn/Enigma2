"""Stałe integracji Enigma2 Monitor & Control.

Podział torów: podzespoły dekodera przez tę integrację (odpytywanie HTTP
status.json wtyczki DecoderMonitoring na porcie 8088; sterowanie
i obraz przez wtyczkę DecoderControl na porcie 8089),
dane antenowe/MUX i TV (kanał, program, czuwanie, nagrywanie)
przez MQTT (push, retained) — tych czujników celowo nie ma tutaj,
tworzy je discovery MQTT.
"""

DOMAIN = "enigma2_monitor_control"
DEFAULT_PORT = 8088

# DecoderControl (osobna wtyczka sterująca) słucha na 8089
DEFAULT_CONTROL_PORT = 8089
DEFAULT_SCAN_INTERVAL = 60

# key, nazwa, jednostka, device_class, ikona, diagnostyka, włączony domyślnie
SENSOR_DESCRIPTIONS = [
    ('cpu_percent', 'Obciążenie procesora', '%', None, 'mdi:cpu-64-bit', False, True),
    ('cpu_temp_c', 'Temperatura CPU', '°C', 'temperature', 'mdi:thermometer', False, True),
    ('cpu_freq_mhz', 'Częstotliwość CPU', 'MHz', 'frequency', 'mdi:speedometer', True, True),
    ('ram_used_percent', 'RAM', '%', None, 'mdi:memory', False, True),
    ('ram_available_mb', 'RAM wolny', 'MB', 'data_size', 'mdi:memory', True, True),
    ('swap_used_percent', 'Swap', '%', None, 'mdi:swap-horizontal', True, True),
    ('swap_used_mb', 'Swap użyty', 'MB', 'data_size', 'mdi:swap-horizontal', True, True),
    ('swap_total_mb', 'Swap rozmiar', 'MB', 'data_size', 'mdi:swap-horizontal', True, True),
    ('load1', 'Load 1m', None, None, 'mdi:gauge', True, True),
    ('load5', 'Load 5m', None, None, 'mdi:gauge', True, True),
    ('load15', 'Load 15m', None, None, 'mdi:gauge', True, True),
    ('disk_root_used_percent', 'Dysk root', '%', None, 'mdi:harddisk', False, True),
    ('disk_hdd_free_gb', 'Wolne /media/hdd', 'GB', 'data_size', 'mdi:harddisk', True, True),
    ('usb_used_percent', 'Pendrive /media/usb', '%', None, 'mdi:usb-flash-drive', False, True),
    ('usb_total_gb', 'Pendrive rozmiar', 'GB', 'data_size', 'mdi:usb-flash-drive', True, True),
    ('usb_free_gb', 'Pendrive wolne', 'GB', 'data_size', 'mdi:usb-flash-drive', True, True),
    ('openatv_version', 'Wersja OpenATV', None, None, 'mdi:information-outline', True, True),
    ('image_slot', 'Slot obrazu', None, None, 'mdi:layers-outline', False, True),
    ('uptime_h', 'Uptime', 'h', 'duration', 'mdi:timer-outline', True, True),
    ('network_rx_kbps', 'Sieć odbiór', 'kbit/s', 'data_rate', 'mdi:download-network', True, False),
    ('network_tx_kbps', 'Sieć wysyłka', 'kbit/s', 'data_rate', 'mdi:upload-network', True, False),
    ('wifi_signal_dbm', 'Sygnał WiFi', 'dBm', 'signal_strength', 'mdi:wifi', True, False),
    ('ip_address', 'Adres IP', None, None, 'mdi:ip-network', True, False),
    ('recordings_count', 'Nagrania na dysku', None, None, 'mdi:folder-play', True, False),
    ('process_count', 'Liczba procesów', None, None, 'mdi:format-list-numbered', True, False),
    ('link_speed_mbps', 'Prędkość łącza LAN', 'Mbit/s', 'data_rate', 'mdi:ethernet', True, False),
    ('gateway_ping_ms', 'Ping do routera', 'ms', 'duration', 'mdi:router-network', True, True),
    ('updates_count', 'Pakiety do aktualizacji', None, None, 'mdi:package-up', True, True),
]

BINARY_SENSOR_DESCRIPTIONS = [
    ('updates_available', 'Aktualizacja Enigmy', None, 'update', 'mdi:package-up', False, True),
]
