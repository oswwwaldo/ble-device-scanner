
# User stories

## Story 1: See what my devices broadcast

As a privacy researcher,
I want to list the BLE devices advertising near me with their address and signal strength,
so that I can show how much a passer-by can passively observe.

Acceptance criteria:

- [ ] Given devices advertising nearby, when I run the scan, then each shows with its address and RSSI.
- [ ] Given a device that stops advertising, when I scan again, then it drops off the main list and logged in a history set

Out of scope: tying a device to a named person, storing results across sessions, following one device over time.
Size: S

## Story 2: See a user interface

As a general end user,
I want to view a user interface of the application,
so that I can see its various functions and settings

Acceptance criteria:

- [ ] Given a device that stops advertising, when I scan again, then it drops off the list.

Out of scope: tying a device to a named person, storing results across sessions, following one device over time.
Size: S