# BLE Device Scanner

See which Bluetooth devices are broadcasting around you through the BLE (Bluetooth Low Energy) protocol stack.

This repositiory houses a few different components meant for a setup using at least two Raspberry Pi Picos 2 W and MicroPython.

This project was built for a research presentation on how eveyrday devices can be recognized and tracked by what they broadcast. So aside from code, it contains my presentation outline, research brief and a few other notes I've made during the duration of this project.

> **Status**: Early in development

```text
Scanning for 120.0 seconds...
5a:10:22:3b:4c:01 None -79 []
74:00:00:00:00:01 Fitness Band -71 [UUID(0x180d)]
```

## Parts

| Folder | Runs on | Job | Status |
| --- | --- | --- | --- |
| `pico-scanner/` | Pico 2 W | Lists nearby BLE devices | Working |
| `pico-beacon/` | Pico 2 W | Broadcasts as `VOL-A`, the demo device | Planned |
| `src/host/` | Laptop | Reads scan results over USB and shows a dashboard | Planned |
| `shared/` | Both Picos | Shared code | In progress |

```mermaid
stateDiagram-v2
    [*] --> UNKNOWN
    UNKNOWN --> PRESENT : beacon heard, strong signal
    PRESENT --> PRESENT : heard again, update last seen
    PRESENT --> GONE : not heard before timeout
    GONE --> PRESENT : heard again, strong signal
```

-`host`
    -`frontend`
    - `backend`

- `pico`
    -`scanner`
    -`beacon`

<!-- Add a screenshot, GIF or sample output here. -->

## Features

- FEATURE_ONE
- FEATURE_TWO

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
    E <-->|history| Q
```

## Getting started

### Requirements

You need a Pico 2 W running MicroPython, a USB data cable, and [uv](https://docs.astral.sh/uv/). To fully make use of this project, it is recommended to have another Pico 2 W to serve as a dedicated beacon object for the scanner Pico to note.

### Installation

```sh
git clone https://github.com/oswwwaldo/ble-device-scanner.git
cd ble-device-scanner
uv sync
uvx mpremote run pico-scanner/scanner.py
```

## Privacy

Scan results can include other people's devices. The planned demo tracks only my own beacon and discards every other address. Please don't publish or track addresses that aren't yours.

### Setup

<!-- Delete this section and .env.example if the project has no settings. -->

Copy the example settings, then fill in your own values:

```sh
cp .env.example .env
```

| Variable | What it does | Required |
| --- | --- | --- |
| `VARIABLE_NAME` | WHAT_IT_DOES | yes |

### Run it

```sh
RUN_COMMAND
```

## Usage

SHORT_EXAMPLE_WITH_EXPECTED_RESULT

## Tests

```sh
TEST_COMMAND
```

## How it's designed

- [Design document](docs/DESIGN.md): requirements, classes, relationships and behavior
- [Decision records](docs/decisions/): the big choices and why they were made

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). To report a security problem, see [SECURITY.md](SECURITY.md).

## Author

**Oswaldo Fabrizio De Los Santos Ascencio** · [@oswwwaldo](https://github.com/oswwwaldo)

## License

Released under the [MIT License](LICENSE).
