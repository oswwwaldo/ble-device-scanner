import asyncio

from machine import Pin

led: Pin = Pin("LED", Pin.OUT)

async def blink(pause: float) -> None:
    """Flip the LED on and off forever, waiting `pause` seconds each time."""
    
    while True:
        led.toggle()
        await asyncio.sleep(pause)