# Design: BLE Design Scanner / Node Network

See which devices are broadcasting around you using BLE, build a Scanner Node network using Raspberry Pi Picos 2 W to demonstrate the danger of tracability and data collection. Send data to a Flask API and React frontend.

**Status:** Working draft from Dec 31, 2026. Nothing here is built except scanning. `DESIGN.md` has the draft 6 diagrams, but some of its text still describes the first version. Where the two disagree, follow this draft.

## Systems diagram

```mermaid
flowchart LR
    subgraph P1["Beacon Pico: MicroPython"]
        B["Beacon"]
    end

    subgraph P2["Scanner Pico: MicroPython"]
        S["Scanner"]
    end

    subgraph BE["Laptop backend: Python 3.14+"]
        R["SerialReader or WifiReceiver"]
        H["HostApp"]
        T["PresenceTracker"]
        G["ScannerRegistry"]
        E["EventStore"]
        A["DashboardApi (Flask)"]
        Q[("SQLite")]
    end

    subgraph FE["Laptop frontend: browser"]
        D["Dashboard (React, TypeScript, SCSS)"]
    end

    B -->|BLE broadcast| S
    S -->|text over USB or Wi-Fi| R
    R -->|Message| H
    H -->|if Log| T
    H -->|if Heartbeat| G
    T -->|Event| E
    E --> A
    G --> A
    T -->|current status| A
    A -->|JSON| D
    D -->|new location| A
    A -->|new location| G
    G <-->|scanner locations| Q
    E <-->|events| Q
```

## Class diagram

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
            +hardware_id: str
            +advertise() None
        }
    }

    namespace ScannerPico_MicroPython {
        class Scanner {
            +scanner_id: str
            -_enrolled_address: str
            -_enrolled_hardware_id: str
            -_peer_addresses: list[str]
            -_nearby: dict[str, Device]
            +scan() None
            +is_enrolled(device: Device) bool
            +nearby_count() int
            +clear_nearby() None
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

`Device` fields other than `address`, `address_type`, `connectable` and `rssi` can be empty, because a device only shares what it chooses to broadcast. The beacon's hardware ID travels inside `manufacturer_data`.

## Beacon status

```mermaid
stateDiagram-v2
    [*] --> UNKNOWN
    UNKNOWN --> PRESENT : heard, never seen before / ENTERED
    UNKNOWN --> PRESENT : heard, has past events / RETURNED
    PRESENT --> PRESENT : heard again, update last seen
    PRESENT --> GONE : silent past timeout / DEPARTED
    GONE --> PRESENT : heard again / RETURNED
```

Becoming `PRESENT` also needs a signal of at least `min_rssi`.

## Messages

Each message is one line of JSON. The values below are made up.

`Log`, sent when the scanner hears the beacon:

```json
{"type": "log", "scanner_id": "e6614c311b7e6f35", "created_at": "2026-12-31T10:00:00", "device": {"address": "28:cd:c1:00:00:01", "name": "VOL-A", "rssi": -62}}
```

The example shows only some of the `Device` fields.

`Heartbeat`, sent every few seconds:

```json
{"type": "heartbeat", "scanner_id": "e6614c311b7e6f35", "created_at": "2026-12-31T10:00:03", "nearby_count": 23}
```

`uptime_seconds` and `peer_rssi` join the heartbeat later.

## Decisions

| Decision | Why |
| --- | --- |
| The Pico checks `is_enrolled()`, not the laptop | Finding the beacon is the Pico's job. Other people's addresses never leave the Pico, so we spend less time with sensitive information |
| The laptop owns each scanner's location | A Pico that just restarted can't be trusted to know where it is |
| Scanners are identified by hardware ID | It stays the same after a restart |
| Events are saved | The system has to remember the beacon when it returns, even after a crash |
| The beacon's current status is not saved | It goes stale. We want it from the live beacon |
| Full logs are not saved | Events already hold the history we need |
| Copies with a timestamp we already have are dropped | The same sighting can arrive over both USB and Wi-Fi |

**What SQLite holds:** events and scanner locations. **What it never holds:** other people's addresses.

## Build order

| When | What |
| --- | --- |
| Now | Beacon, address filter, USB to laptop, present and gone logic, dashboard |
| Next | SQLite, changing a scanner's location |
| After that | Webcam moment[^face] |
| Later | Wi-Fi, power bank, remote commands, several scanners, scanners checking each other |

## Open questions

- [ ] Does the beacon's address stay the same after it's unplugged?
- [ ] How long is the beacon's longest silence while sitting still? Set `timeout_seconds` to two or three times that. Starting guess: 5
- [ ] What should `min_rssi` be?
- [ ] The beacon's name must be 13 characters or fewer, or its hardware ID won't fit in the main broadcast. What's the final name?
- [ ] How long is each short scan before `clear_nearby()` runs?
- [ ] For the webcam: what exactly is saved, for how long, and what happens to other faces in the picture?

## To fix in the current code

- [ ] `scanner.py` uses active mode, which sends requests to nearby devices. Switch to passive before the demo
- [ ] `scanner.py` prints every address to the laptop. Filter first, then send

[^face]: For the demonstration, my laptop takes a picture of my own face, uses facial recognition to analyze it, and stores the result in a profile linked to my beacon. It shows how an anonymous signal becomes a named person after one link. This isn't in the class diagram yet.




















[One or two sentences on what this system is and who it's for.]

The [client]'s requests:

> - [Request 1]
> - [Request 2]
> - [Request 3]
> - [Request 4]

## 1. Class diagram

```mermaid
classDiagram
    class ClassA {
        +public_attribute: type
        -_non_public_attribute: type
        +method(parameter) ReturnType
    }
    class ClassB {
        +public_attribute: type
    }
    class ClassC {
        +class_a: ClassA
        +class_b: ClassB
        -_status: str
        +status: str
        +method() None
    }
    ClassA --> ClassB : holds many
    ClassA --> ClassC : holds many
    ClassC --> ClassB : refers to one
```

## 2. What each class owns

**`[ClassA]`**

- **Owns:** [what facts and collections does it hold?]
- **Can do:** [what actions is it responsible for?]
- **Non-public:**
  - `[_attribute]`: [what could go wrong if any code could change this directly?]
  - `[method()]`: [does it hand back a new list or the real one, and why?]

**`[ClassB]`**

- **Owns:** [ ]
- **Can do:** [ ] (or "nothing; it only holds facts")
- **Non-public:** [ ] (or "none")

**`[ClassC]`**

- **Owns:** [ ]
- **Can do:** [ ]
- **Non-public:**
  - `[_attribute]`: [which methods may change it, and what breaks if others can?]

## 3. Relationships

- `[ClassA] -> [ClassB]`, one-way. It answers "[what question?]" in [one step / by searching a list]. [Why doesn't the other side need a reference back?]
- `[ClassA] -> [ClassC]`, one-way. It answers "[what question?]" [how?].
- `[ClassC] <-> [ClassB]`, bidirectional. `[c.b]` answers "[what question, and who asks it?]". `[b.cs]` answers "[what question, and how often is it asked?]". `[ClassA.method()]` keeps the two sides in step by [how?].

## 4. Design strategies

**Coordinator:** `[Class]`

- **Collections it owns:** [ ]
- **Rules it enforces:** [which rules involve more than one object?]

**Status-driven behavior:** `[Class]`

- **Statuses:** `'[status_1]'`, `'[status_2]'`, `'[status_3]'`

**Intermediary:** `[Class]`

- **Connects:** [which two objects?]
- **Data that belongs to the pairing:** [what fact belongs to the pair, and not to either one alone? Why?]

**Status-by-method table.**

**`'[status_1]'`**

- `[method_1()]`: [moves to `'[status]'` / refused]
- `[method_2()]`: [moves to `'[status]'` / refused]

**`'[status_2]'`**

- `[method_1()]`: [ ]
- `[method_2()]`: [ ]

**`'[status_3]'`**

- `[method_1()]`: [ ]
- `[method_2()]`: [ ]

**Creator.**

- `[Class.method(parameters)]` creates each `[Class]`. [Who does this in real life? What needs to be checked before the object exists?]

## 5. One design decision you struggled with

I had to decide whether [option A] or [option B]. With [option A], [how it works, its benefit and its cost]. With [option B], [how it works, its benefit and its cost]. I chose [option] because [reason tied to how the system is used], and I [how you handled its downside].