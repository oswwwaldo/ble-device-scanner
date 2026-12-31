from collections.abc import AsyncIterator, Generator, Iterable
from types import TracebackType
from typing import Any, Self

import bluetooth

class ScanResult:
    device: Device
    rssi: int
    def name(self) -> str | None: ...
    def services(self) -> Generator[bluetooth.UUID]: ...


class scan:
    def __init__(self, duration_ms: int, *, active: bool = False) -> None: ...
    async def __aenter__(self) -> Self: ...
    async def __aexit__(self, *args: object) -> None: ...
    def __aiter__(self) -> AsyncIterator[ScanResult]: ...

async def advertise( 
    interval_us: int,
    adv_data: bytes | None = None,
    resp_data: bytes | None = None,
    connectable: bool = True,
    limited_disc: bool = False,
    br_edr: bool = False,
    name: str | None = None,
    services: Iterable[bluetooth.UUID] | None = None,
    appearance: int = 0,
    manufacturer: tuple[int, bytes] | None = None,
    timeout_ms: int | None = None,
) -> DeviceConnection: ...

class DeviceTimeout:
    def __init__(self, connection: DeviceConnection | None, timeout_ms: int) -> None: ...
    def __enter__(self) -> Self: ...
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None: ...

class Device:
    addr_type: int
    addr: bytes
    def __init__(self, addr_type: int, addr: bytes | str) -> None: ...
    def addr_hex(self) -> str: ...
    async def connect(
        self,
        timeout_ms: int = 10000,
        scan_duration_ms: int | None = None,
        min_conn_interval_us: int | None = None,
        max_conn_interval_us: int | None = None,
    ) -> DeviceConnection: ...

class DeviceConnection:
    device: Device
    encrypted: bool
    authenticated: bool
    bonded: bool
    key_size: int
    mtu: int | None

    def __init__(self, device: Device) -> None: ...
    async def disconnect(self, timeout_ms: int = 2000) -> None: ...
    async def disconnected(self, timeout_ms: int | None = None) -> None: ...
    def is_connected(self) -> bool: ...
    def timeout(self, timeout_ms: int) -> DeviceTimeout: ...
    async def exchange_mtu(self, mtu: int | None = None, timeout_ms: int = 1000) -> int: ...
    async def service(self, uuid: bluetooth.UUID, timeout_ms: int = 2000) -> Any: ...
    def services(self, uuid: bluetooth.UUID | None = None, timeout_ms: int = 2000) -> AsyncIterator[Any]: ...
    async def pair(
        self,
        bond: bool = True,
        le_secure: bool = True,
        mitm: bool = False,
        io: int = 3,
        timeout_ms: int = 20000,
    ) -> None: ...
    async def l2cap_accept(self, psm: int, mtu: int, timeout_ms: int | None = None) -> Any: ...
    async def l2cap_connect(self, psm: int, mtu: int, timeout_ms: int = 1000) -> Any: ...
    async def __aenter__(self) -> Self: ...
    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None: ...
