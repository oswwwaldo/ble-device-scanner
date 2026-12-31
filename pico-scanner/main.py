import asyncio

import machine
import scanner

from shared import board
from shared.blink import blink
from shared.device import Device

print(board.__file__)


class Scanner:
    def __init__(self) -> None:

        self.scanner_id: str = machine.unique_id().hex().upper()

        self._enrolled_address: str = "" # a hardcoded address for `Beacon`s
        self._enrolled_hardware_id: str = "" # a hardcoded id for `Beacon`s

        self._peer_addresses: list[str] = []
        self._nearby: dict[str, Device] = {}

    @property
    def enrolled_address(self) -> str:
        return self._enrolled_address

    @enrolled_address.setter
    def enrolled_address(self, value: str) -> None:
        self._enrolled_address = value

    @property
    def enrolled_hardware_id(self) -> str:
        return self._enrolled_hardware_id

    @enrolled_hardware_id.setter
    def enrolled_hardware_id(self, value: str) -> None:
        self._enrolled_address = value

    @property
    def peer_addresses(self) -> list[str]:
        return self._peer_addresses

    @peer_addresses.setter
    def peer_addresses(self, value: list[str]) -> None:
        self._peer_addresses = value

    @property
    def nearby(self) -> dict[str, Device]:
        return self._nearby

    @nearby.setter
    def nearby(self, value: dict[str, Device]) -> None:
        self._nearby = value

    def scan(self, ) -> None:
        asyncio.run(scanner.scan_ble(duration_ms=120_000, use_active_mode=True))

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


async def main() -> None:
    s: Scanner = Scanner()
    print(f"The scanner ID is {s.scanner_id}")
    await asyncio.gather(  
        scanner.scan_ble(duration_ms=120_000, use_active_mode=False),
        blink(1.0),
    )


if __name__ == "__main__":
    asyncio.run(main())