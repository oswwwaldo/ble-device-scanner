import asyncio

import aioble
import bluetooth


async def scan_ble(*, duration_ms: int, use_active_mode: bool) -> None:
    """Scan for nearby BLE devices and print each result.

    Prints the address, name, RSSI and advertised service UUIDs. A device
    can be printed more than once, for example when its RSSI changes.

    Args:
        duration_ms: How long to scan, in milliseconds.
        use_active_mode: If True, send scan requests to ask devices for
            extra data, which often includes their name. If False, only
            listen, without transmitting anything.
    """
    seconds: float = duration_ms / 1000
    print(f"Scanning for {seconds} seconds...")

    async with aioble.scan(duration_ms=duration_ms, active=use_active_mode) as scanner:
        async for result in scanner:
            address: str = result.device.addr_hex()
            name: str | None = result.name()
            rssi: int = result.rssi
            services: list[bluetooth.UUID] = list(result.services())

            print(address, name, rssi, services)


if __name__ == "__main__":
    asyncio.run(scan_ble(duration_ms=120_000, use_active_mode=True))