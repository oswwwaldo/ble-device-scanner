import asyncio

import aioble


async def scan_ble():
    print("Scanning for 120 seconds...")
    # active=True fetches device names stored in scan response packets
    async with aioble.scan(duration_ms=120000, active=True) as scanner:
        async for result in scanner:
            print(
                result.device.addr_hex(),
                result.name(),
                result.rssi,
                list(result.services()),
            )

asyncio.run(scan_ble())
