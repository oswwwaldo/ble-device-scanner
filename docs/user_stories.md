# User stories

## Story 1: See what my devices broadcast

As a privacy researcher,
I want to list the BLE devices advertising near me with their address and signal strength,
so that I can show how much a passer-by can passively observe.

Acceptance criteria:

- [ ] Given devices advertising nearby, when I run the scan, then each shows with its address and RSSI.
- [ ] Given a scan that has ended, when I look for saved results, then no addresses were stored.

Out of scope: tying a device to a named person, storing results across sessions, following any device except my own beacon.
Size: S
Stage: MVP

## Story 2: See a user interface

As an audience member,
I want to see the beacon's status and history on a dashboard,
so that I can understand what a hidden scanner learns without reading code.

Acceptance criteria:

- [ ] Given the beacon is nearby, when I look at the dashboard, then it shows as present with its last seen time.
- [ ] Given a new event, when it is saved, then it appears on the dashboard within two seconds.
- [ ] Given other devices nearby, when I look at the dashboard, then none of their names or addresses appear.

Out of scope: accounts, settings, access from other computers.
Size: M
Stage: MVP

## Story 3: Recognize my beacon when it returns

As a presenter,
I want the system to notice when my beacon leaves and comes back,
so that I can show that a device can be recognized without anyone's knowledge.

Acceptance criteria:

- [ ] Given the beacon was never seen, when it is heard with a strong signal, then an ENTERED event is saved.
- [ ] Given the beacon is present, when it stays silent past the timeout, then a DEPARTED event is saved.
- [ ] Given the beacon is gone, when it is heard again, then a RETURNED event is saved.
- [ ] Given the beacon restarts, when it broadcasts again, then it is still recognized as `VOL-A`.

Out of scope: following any device except my own beacon.
Size: M
Stage: MVP

## Story 4: Count the devices around me

As an audience member,
I want to see how many devices are broadcasting right now,
so that I think about the ones in my own pocket.

Acceptance criteria:

- [ ] Given devices nearby, when I look at the dashboard, then it shows a count and no addresses.

Out of scope: an exact number of people, since one device can use several addresses.
Size: S
Stage: Later

## Story 5: See which room the beacon is in

As a presenter,
I want several scanners to report on the same beacon,
so that I can show how a network of them could follow someone through a building.

Acceptance criteria:

- [ ] Given two scanners, when the beacon moves to another room, then a MOVED event is saved.
- [ ] Given the beacon is between two scanners, when their signals are close, then the room does not flip back and forth.

Out of scope: exact position within a room.
Size: L
Stage: Later

## Story 6: Know which scanners are working

As a developer,
I want to see every scanner and whether it is online,
so that I don't mistake an unplugged scanner for a beacon that left.

Acceptance criteria:

- [ ] Given a scanner that stops sending heartbeats, when its limit passes, then it shows as offline.
- [ ] Given that scanner was the last to hear the beacon, when it goes offline, then no DEPARTED event is saved.

Out of scope: restarting a scanner from the dashboard.
Size: M
Stage: Later
