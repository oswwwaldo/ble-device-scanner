import asyncio
import time

import aioble

from shared import blink, board

ADVERTISE_INTERVAL_US: int = 250_000 
"""The interval at which BLE packets are sent measured in microseconds (us)."""

TEST_COMPANY_ID: int = 0xFFFF 
"""Reserved for testing"""

class Beacon:
    """Broadcasts a label and this Pico's hardware ID over BLE."""

    def __init__(self, label: str) -> None:
        self.label: str = label
        self.hardware_id: bytes = board.get_board_id().raw

    async def advertise(self, print_statements: bool = False) -> None:
        """Broadcast BLE packets via aioble until the program is stopped."""
        
        if print_statements:
            print(f"Started at {time.ticks_ms()} ms")
            print(f"Name: {self.label}")
            print(f"Hardware ID: {self.hardware_id.hex(' ')}")
            print(f"Interval: {ADVERTISE_INTERVAL_US // 1000} ms")
                    
        await aioble.advertise(
            interval_us = ADVERTISE_INTERVAL_US,
            name = self.label,
            manufacturer = (TEST_COMPANY_ID, self.hardware_id),
            connectable = False,
        )

    async def report_status(self, every_seconds: int) -> None:
        """Print a status line forever, once every `every_seconds` seconds."""
        
        seconds: int = 0
        while True:
            await asyncio.sleep(every_seconds)
            seconds += every_seconds
            packets: int = seconds * 1_000_000 // ADVERTISE_INTERVAL_US
            print(f"Still broadcasting: {seconds} s, about {packets} packets")

async def main() -> None:
    beacon: Beacon = Beacon(label="VOL-A")
    print(f"Broadcasting as {beacon.label}")
    await asyncio.gather(  # pyright: ignore[reportUnknownMemberType]
        beacon.advertise(print_statements=True),
        beacon.report_status(every_seconds=5),
        blink.blink(0.1),
    )


if __name__ == "__main__":
    asyncio.run(main())