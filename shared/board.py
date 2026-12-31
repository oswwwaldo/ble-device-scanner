import bluetooth
import machine
import network


class BoardId:
    """Hardware unique ID in raw and formatted forms."""

    def __init__(self, raw: bytes) -> None:
        self.raw: bytes = raw
        self.formatted: str = raw.hex().upper()


class WiFiMAC:
    """Wi-Fi MAC address in raw and formatted forms."""

    def __init__(self, raw: bytes) -> None:
        self.raw: bytes = raw
        self.address: str = raw.hex(":").upper()


class BLEMAC:
    """BLE address type and MAC address in raw and formatted forms."""

    def __init__(self, addr_type: int, raw: bytes) -> None:
        self.addr_type: int = addr_type
        self.raw: bytes = raw
        self.address: str = raw.hex(":").upper()


class DeviceInfo:
    """Combined hardware, Wi-Fi, and BLE identifiers for a Pico."""

    def __init__(self, board: BoardId, wifi: WiFiMAC, ble: BLEMAC) -> None:
        self.board: BoardId = board
        self.wifi: WiFiMAC = wifi
        self.ble: BLEMAC = ble


def get_board_id() -> BoardId:
    """Read the board/flash unique ID (matches USB serial number)."""

    return BoardId(machine.unique_id())


def get_wifi_mac() -> WiFiMAC:
    """Activate the CYW43439 Wi-Fi interface and read its MAC address."""

    wlan: network.WLAN = network.WLAN(network.STA_IF)
    wlan.active(True)
    mac_bytes: bytes = wlan.config("mac")
    return WiFiMAC(mac_bytes)


def get_ble_mac() -> BLEMAC:
    """Activate BLE and read its address type and MAC address."""

    ble: bluetooth.BLE = bluetooth.BLE()
    ble.active(True)
    addr_type: int
    mac_bytes: bytes
    addr_type, mac_bytes = ble.config("mac")  # pyright: ignore[reportUnknownMemberType]
    return BLEMAC(addr_type, mac_bytes)


def report(info: DeviceInfo) -> None:
    print(f"Board UID (USB): {info.board.formatted}")
    print(f"Wi-Fi MAC:       {info.wifi.address}")
    print(f"BLE MAC:         {info.ble.address}")

def detailed_report(info: DeviceInfo) -> None:
    """Print hardware, Wi-Fi, and BLE identifiers."""
    
    print(f"Raw ID: bytes = {info.board.raw}")
    print(f"Board ID: str = {info.board.formatted}")

    print(f"Wi-Fi MAC Bytes: bytes = {info.wifi.raw}")
    print(f"Wi-Fi MAC Address: str = {info.wifi.address}")

    print(f"BLE Address Type: int = {info.ble.addr_type}")
    print(f"BLE MAC Address Bytes: bytes = {info.ble.raw}")
    print(f"BLE MAC Address: str = {info.ble.address}")


def initialize(print_report: bool = False) -> DeviceInfo:
    """Collect all Pico identifiers, optionally print a report, and return them."""

    info: DeviceInfo = DeviceInfo(
        board=get_board_id(),
        wifi=get_wifi_mac(),
        ble=get_ble_mac(),
    )

    if print_report:
        report(info)
    return info
