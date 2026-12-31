# Design: BLE Device Scanner

**Problem:** People carry Bluetooth devices that broadcast constantly, and most don't know that a hidden receiver could use those broadcasts to recognize a device each time it returns. This system demonstrates that safely, using only a beacon I own.

**Status:** Draft

## Requirements

| # | Request | Stage | Handled by |
| --- | --- | --- | --- |
| R1 | Broadcast as `VOL-A` from the same address, even after a restart | MVP | `Beacon.advertise()` |
| R2 | List nearby BLE devices with their address and signal strength, in a test terminal only | MVP | `Scanner.scan()` |
| R3 | In the demo, never save anyone else's address or show it on the dashboard | MVP | `Scanner.is_enrolled()` |
| R4 | Get scan results from the Pico to the laptop over USB | MVP | `SerialReader.read()` |
| R5 | Decide whether the beacon is here or gone | MVP | `PresenceTracker.handle()`, `PresenceTracker.check_timeout()` |
| R6 | Keep a timestamped history of the beacon | MVP | `EventStore.add()` |
| R7 | Show status and history on a dashboard | MVP | `DashboardApi.get_device()`, `DashboardApi.get_events()` |
| R8 | Show a live count of nearby devices without saving them | Later | `Scanner.nearby_count()`, `Heartbeat` |
| R9 | List every scanner and whether it is online | Later | `ScannerRegistry.all()`, `DashboardApi.get_scanners()` |
| R10 | Show which room the beacon is in, using several scanners | Later | `PresenceTracker.strongest_scanner()` |
| R11 | Accept scan results over Wi-Fi | Later | `WifiReceiver.read()` |

## 1. Class diagram

Classes are grouped by the machine they run on. Objects can't cross between machines, only text can. That is why `Scanner` sends messages and the laptop builds its own objects from them.

```mermaid
classDiagram
    namespace Shared {
        class Device {
            +address: str
            +address_type: int
            +name: str
            +manufacturer_id: int
            +manufacturer_data: bytes
            +service_uuids: list[str]
            +connectable: bool
            +tx_power: int
            +appearance: int
            +flags: int
            +rssi: int
        }
    }

    namespace BeaconPico_MicroPython {
        class Beacon {
            +label: str
            +advertise() None
        }
    }

    namespace ScannerPico_MicroPython {
        class Scanner {
            +scanner_id: str
            -_enrolled_address: str
            -_peer_addresses: list[str]
            -_nearby: dict[str, Device]
            +scan() None
            +is_enrolled(address: str) bool
            +nearby_count() int
            +build_log(device: Device) str
            +build_heartbeat() str
            +send(text: str) None
            +advertise() None
        }
    }

    namespace Laptop_Python_3_14 {
        class HostApp {
            <<entry point>>
            -_sources: list[LogSource]
            +run() None
            +tick(now: datetime) None
        }
        class LogSource {
            <<interface>>
            +read() Message
        }
        class SerialReader {
            +port: str
            +read() Message
        }
        class WifiReceiver {
            -_secret_key: str
            +read() Message
        }
        class Message {
            <<abstract>>
            +scanner_id: str
            +created_at: datetime
        }
        class Log {
            +device: Device
        }
        class Heartbeat {
            +nearby_count: int
            +uptime_seconds: int
            +peer_rssi: dict[str, int]
        }
        class PresenceTracker {
            +timeout_seconds: int
            +min_rssi: int
            +switch_margin_db: int
            -_recent_rssi: dict[str, list[int]]
            +handle(log: Log) None
            +is_duplicate(log: Log) bool
            +check_timeout(now: datetime) None
            +strongest_scanner() str
        }
        class TrackedDevice {
            +label: str
            +battery: int
            +last_seen: datetime
            +current_scanner_id: str
            -_status: PresenceStatus
            +status: PresenceStatus
            +mark_present(log: Log) None
            +mark_gone() None
        }
        class PresenceStatus {
            <<enumeration>>
            UNKNOWN
            PRESENT
            GONE
        }
        class ScannerRegistry {
            -_nodes: dict[str, ScannerNode]
            +record(heartbeat: Heartbeat) None
            +is_online(scanner_id: str) bool
            +set_location(scanner_id: str, location: str) None
            +needs_check(scanner_id: str) bool
            +all() list[ScannerNode]
        }
        class ScannerNode {
            +scanner_id: str
            +location: str
            +last_heartbeat: datetime
            +last_confirmed: datetime
            +nearby_count: int
            +usual_peer_rssi: dict[str, float]
        }
        class EventStore {
            -_events: list[Event]
            +add(event: Event) None
            +recent(limit: int) list[Event]
            +has_seen_before() bool
        }
        class Database {
            <<SQLite>>
            +path: str
            +save_event(event: Event) None
            +load_events() list[Event]
            +save_location(scanner_id: str, location: str) None
            +load_locations() dict[str, str]
        }
        class Event {
            +kind: EventKind
            +scanner_id: str
            +happened_at: datetime
        }
        class EventKind {
            <<enumeration>>
            ENTERED
            DEPARTED
            RETURNED
            MOVED
        }
        class DashboardApi {
            <<Flask>>
            +get_device() dict
            +get_events() list[dict]
            +get_scanners() list[dict]
            +set_location(scanner_id: str, location: str) None
        }
    }

    namespace Browser_TypeScript {
        class Dashboard {
            <<React>>
        }
    }

    Scanner ..> Beacon : hears over BLE
    Scanner --> Device : counts, in memory only
    Scanner ..> Scanner : hears its peers
    Beacon --|> Device : is a
    TrackedDevice --|> Device : is a

    HostApp --> LogSource : reads from one or both
    HostApp --> PresenceTracker : passes logs, checks clock
    HostApp --> ScannerRegistry : passes heartbeats
    HostApp --> DashboardApi : starts

    SerialReader ..|> LogSource : is a
    WifiReceiver ..|> LogSource : is a
    Scanner ..> SerialReader : sends text over USB
    Scanner ..> WifiReceiver : sends text over Wi-Fi
    LogSource ..> Message : creates one per read
    Log --|> Message : is a
    Log --> Device : carries a copy of
    Heartbeat --|> Message : is a

    PresenceTracker ..> Log : receives
    PresenceTracker --> TrackedDevice : updates
    PresenceTracker --> EventStore : saves events
    PresenceTracker --> ScannerRegistry : checks who is online
    TrackedDevice --> PresenceStatus : has one

    ScannerRegistry --> ScannerNode : holds many
    EventStore --> Event : holds many
    Event --> EventKind : has one
    EventStore --> Database : saves and loads events
    ScannerRegistry --> Database : saves and loads locations

    Dashboard ..> DashboardApi : gets JSON, sends new location
    DashboardApi --> TrackedDevice : reads
    DashboardApi --> EventStore : reads
    DashboardApi --> ScannerRegistry : reads, sets location
```

```mermaid
stateDiagram-v2
    [*] --> UNKNOWN
    UNKNOWN --> PRESENT : heard, never seen before / ENTERED
    UNKNOWN --> PRESENT : heard, has past events / RETURNED
    PRESENT --> PRESENT : heard again, update last seen
    PRESENT --> GONE : silent past timeout / DEPARTED
    GONE --> PRESENT : heard again / RETURNED
```

The React dashboard isn't a class here. It's a separate program that calls `DashboardApi`.

## 2. Classes

| Class | Stage | Owns | Can do |
| --- | --- | --- | --- |
| `Beacon` | MVP | Its label, `VOL-A` | Broadcast |
| `Scanner` | MVP | Its ID, the enrolled address, a temporary list of nearby devices | Scan, drop addresses that aren't enrolled, count, send messages |
| `Device` | Later | What a device broadcasts | Nothing, it only holds facts |
| `HostApp` | MVP | The other laptop objects | Read messages, send each to the right place, check the clock every second |
| `LogSource` | MVP | Nothing | Define what every source of messages must do |
| `SerialReader` | MVP | The USB port | Turn lines of USB text into messages |
| `WifiReceiver` | Later | The secret key | Turn Wi-Fi requests into messages |
| `Message` | MVP | Which scanner sent it, and when it arrived | Nothing, it only holds facts |
| `Log` | MVP | One sighting of the beacon | Nothing, it only holds facts |
| `Heartbeat` | Later | One "I'm still on" message, with the device count | Nothing, it only holds facts |
| `PresenceTracker` | MVP | The rules and recent signal strengths | Decide present, gone and which room |
| `TrackedDevice` | MVP | The beacon's current state | Change its own status safely |
| `ScannerRegistry` | Later | Every scanner | Record heartbeats, say who is online |
| `ScannerNode` | Later | The laptop's record of one scanner | Nothing, it only holds facts |
| `EventStore` | MVP | The beacon's history | Add events, return recent ones |
| `Event` | MVP | One thing that happened | Nothing, it only holds facts |
| `DashboardApi` | MVP | Nothing of its own | Answer the dashboard's requests |

`Device.name`, `Device.manufacturer`, `Device.tx_power` and `TrackedDevice.battery` can be `None`, because a device only shares what it chooses to broadcast.

**Non-public attributes**

- `Scanner._nearby`: if other code could read it, someone else's address could end up in a log or on the dashboard.
- `TrackedDevice._status`: if any code could set it, the status could become `GONE` with no matching `DEPARTED` event. The dashboard and the history would then disagree. `status` is read-only, and changes only through `mark_present()` and `mark_gone()`.
- `PresenceTracker._recent_rssi`: changing it from outside could move the beacon to the wrong room.
- `EventStore._events`: `recent()` returns a new list, so a caller can't erase history by accident. `ScannerRegistry.all()` does the same.

## 3. Relationships

| From | To | Question it answers | Found by |
| --- | --- | --- | --- |
| `HostApp` | `LogSource` | What message came in next? | one step |
| `HostApp` | `PresenceTracker` | Who handles this log? | one step |
| `HostApp` | `ScannerRegistry` | Who handles this heartbeat? | one step |
| `PresenceTracker` | `TrackedDevice` | What state is the beacon in? | one step |
| `PresenceTracker` | `EventStore` | Where do I save what changed? | one step |
| `PresenceTracker` | `ScannerRegistry` | Did the beacon leave, or did the scanner turn off? | one step |
| `ScannerRegistry` | `ScannerNode` | When did this scanner last check in? | one step, dictionary key |
| `EventStore` | `Event` | What happened recently? | end of a list |
| `DashboardApi` | `TrackedDevice`, `EventStore`, `ScannerRegistry` | What should the dashboard show? | one step |

All relationships are one-way, so there are no two sides to keep in sync.

## 4. Behavior

### Beacon status

```mermaid
stateDiagram-v2
    [*] --> UNKNOWN
    UNKNOWN --> PRESENT : heard, strong signal / ENTERED
    PRESENT --> PRESENT : heard again, update last seen
    PRESENT --> GONE : silent past timeout / DEPARTED
    GONE --> PRESENT : heard, strong signal / RETURNED
```

| Current status | `mark_present()` | `mark_gone()` |
| --- | --- | --- |
| `UNKNOWN` | `PRESENT` | refused |
| `PRESENT` | `PRESENT`, updates `last_seen` | `GONE` |
| `GONE` | `PRESENT` | refused |

- **Starting status:** `UNKNOWN`
- **Final statuses:** none, since the beacon can always return
- **What "refused" does:** raises `ValueError`

### From broadcast to dashboard

```mermaid
sequenceDiagram
    participant B as Beacon
    participant S as Scanner
    participant R as SerialReader
    participant H as HostApp
    participant T as PresenceTracker
    participant V as TrackedDevice
    participant E as EventStore
    participant A as DashboardApi
    participant D as React dashboard

    B->>S: BLE broadcast
    S->>S: Drop it if not enrolled
    S->>R: Line of text over USB
    H->>R: read()
    R-->>H: Log
    H->>T: handle(log)
    T->>V: mark_present(log)
    opt Status changed
        T->>E: add(event)
    end

    loop Every second
        H->>T: check_timeout(now)
        opt Silent too long
            T->>V: mark_gone()
            T->>E: add(DEPARTED)
        end
    end

    loop Every second
        D->>A: GET /api/device and /api/events
        A->>V: Read status
        A->>E: recent(limit)
        A-->>D: JSON
    end
```

The clock check is separate because a device never says it left. It just goes quiet.

### API routes

| Route | Stage | Returns or does |
| --- | --- | --- |
| `GET /api/device` | MVP | The beacon's status, last seen time and scanner |
| `GET /api/events` | MVP | Recent events, newest first |
| `GET /api/scanners` | Later | Every scanner, its location, and whether it's online |
| `POST /api/messages` | Later | Receives logs and heartbeats from Wi-Fi scanners. Needs the secret key |

### Rules

| Rule | Kind | Enforced in |
| --- | --- | --- |
| Only the enrolled address leaves the scanner | check | `Scanner.is_enrolled()` |
| Arriving needs a signal of at least `min_rssi`; staying present doesn't | check | `PresenceTracker.handle()` |
| Every status change also saves one event | knock-on effect | `PresenceTracker` |
| If the beacon's scanner is offline, don't mark the beacon gone | check | `PresenceTracker.check_timeout()` |
| Change rooms only if another scanner's average is stronger by `switch_margin_db` | check | `PresenceTracker.strongest_scanner()` |
| The laptop sets the time on each message, since a Pico may not know the real time | stored format | `LogSource.read()` |
| Addresses are stored in lowercase with colons | stored format | `LogSource.read()` |

### Who creates what

| Object created | Created by | Checked before it exists |
| --- | --- | --- |
| `Log`, `Heartbeat` | `SerialReader` or `WifiReceiver` | The text is complete and valid; bad lines are skipped |
| `Event` | `PresenceTracker` | The status or room really changed |
| `TrackedDevice` | `HostApp`, once at startup | The enrolled address is set |
| `ScannerNode` | `ScannerRegistry` | The scanner ID is known |
| `Device` | `Scanner` | Nothing; it's cleared from memory after each scan |

## 5. Decisions

### Drop other people's addresses on the scanner

- **Options:** filter on the Pico, or filter on the laptop
- **Trade-offs:** filtering on the laptop is easier to change, but other people's addresses would leave the Pico
- **Choice and why:** filter on the Pico, because of R3
- **Cost I accepted:** changing the enrolled address means updating the Pico

### Keep history in one place

- **Options:** history in `TrackedDevice`, or in `EventStore`
- **Trade-offs:** history on the device is easy to find, but two copies could disagree
- **Choice and why:** `EventStore` keeps history, and `TrackedDevice` keeps only the current state
- **Cost I accepted:** history is lost when the program stops, since it's only in memory

### USB first, Wi-Fi later

- **Options:** USB, or Wi-Fi
- **Trade-offs:** USB works without a network but needs a cable; Wi-Fi allows scanners in many rooms
- **Choice and why:** USB, so the demo still works if the room's Wi-Fi fails
- **Cost I accepted:** one scanner at first. `LogSource` limits this, because Wi-Fi only adds a new class

### Flask on the laptop

- **Options:** Flask on the laptop, or Cloudflare Workers
- **Trade-offs:** Workers would let anyone open the dashboard, but the demo would need the internet
- **Choice and why:** Flask, which also fits my goal of learning it
- **Cost I accepted:** the dashboard only runs on my laptop

## 6. Open questions

- [ ] Does the beacon's address stay the same after unplugging it? (test: restart it and scan again)
- [ ] How long should `timeout_seconds` be? Starting guess: 10 (test: walk out with the beacon)
- [ ] What should `min_rssi` be? (test: measure RSSI inside and just outside the room)
- [ ] Is a 6 dB `switch_margin_db` enough? (test: stand between two scanners)
- [ ] Should the demo scan passively? `scanner.py` currently uses active mode, which transmits
- [ ] `Device` is used on the Pico and the laptop. Does it live in `shared/`, or does each side get its own?
