import asyncio

import bluetooth
import machine
import network
import scanner


class Device:
    pass

class Scanner:
    def __init__(self) -> None:
        # 1. Board / Flash Unique ID (matches USB Serial Number)
        raw_id: bytes = machine.unique_id()
        board_id: str = raw_id.hex().upper()

        # 2. Initialize CYW43439 wireless chip to read MACs
        wlan: network.WLAN = network.WLAN(network.STA_IF)
        wlan.active(True)
        wifi_mac_bytes: bytes = wlan.config("mac")
        wifi_mac: str = wifi_mac_bytes.hex(":").upper()

        # 3. Optional: BLE Public/Static MAC (typically Wi-Fi MAC + 1 on the last byte)
        ble: bluetooth.BLE = bluetooth.BLE()
        ble.active(True)
        addr_type: int
        ble_mac_bytes: bytes
        addr_type, ble_mac_bytes = ble.config("mac")
        ble_mac: str = ble_mac_bytes.hex(":").upper()

        print(f"Board UID (USB): {board_id}")
        print(f"Wi-Fi MAC:       {wifi_mac}")
        print(f"BLE MAC:         {ble_mac}")

        self.scanner_id: str = machine.unique_id().hex().upper()

        self.enrolled_address: str = "" # a hardcoded address for `Beacon`s
        self.enrolled_hardware_id: str = "" # a hardcoded id for `Beacon`s

        self.peer_addresses: list[str] = []
        self.nearby: dict[ str, Device] = {}

    def scan(self, ) -> None:
        raise NotImplementedError

    def is_enrolled(self, device: Device) -> bool:
        raise NotImplementedError

    def nearby_count(self) -> int:
        raise NotImplementedError

    def clear_nearby(self) -> None:
        raise NotImplementedError

    def build_log(self, device: Device) -> str:
        raise NotImplementedError

    def build_heartbeat(self) -> str:
        raise NotImplementedError

    def send(self, text: str) -> None:
        raise NotImplementedError

    def advertise(self) -> None:
        raise NotImplementedError


if __name__ == "__main__":
    s: Scanner = Scanner()
    print(f'The scanner ID is {s.scanner_id}')
    asyncio.run(scanner.scan_ble(duration_ms=120_000, use_active_mode=True))
