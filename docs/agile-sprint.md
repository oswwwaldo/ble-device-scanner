# Project: BLE Scanner Demo — Agile Board

**MVP Goal:**

Show a single enrolled Pico beacon (`VOL-A`) leaving and returning on a laptop dashboard over USB serial, discarding all other addresses.
**Board Columns:** `To Do` | `Doing` (WIP Limit: 1–2) | `Done`

---

## Current Sprint

- **Sprint #:** 1
- **Dates:** Dec 9 – Dec 16
- **Sprint Goal:** Complete research milestones first; finish initial Pico setup and `aioble` learning spike.

### Sprint Backlog (2–3 cards max)

- [ ] **#1:** [Card title]
- [ ] **#2:** [Card title]

---

## Issue / Card Template [^1]

```markdown

### [Card Title]
**Type:** Outcome | Spike (Learning)

**User Story**
As a [presenter / developer / audience member],
I want [specific outcome],
so that [why it matters].

**Acceptance Criteria**
- [ ] [Observable, testable condition 1]
- [ ] [Observable, testable condition 2]
- [ ] [Edge case or failure behavior, if any]

**30-Second Demo:** [What I can show or prove when this moves to Done]

---

**Backlog (MVP — Next Up)**

[ ] Beacon advertises VOL-A with a stable address across reboots
[ ] Pure-Python presence state machine tested on laptop
[ ] Scanner filters to enrolled address only
[ ] Laptop turns USB lines into logs and skips bad ones
[ ] Status changes save ENTERED, DEPARTED and RETURNED events
[ ] Dashboard shows the beacon's status and history

**Stretch (Do NOT pull until MVP works)**

[ ] Swap USB serial for Wi-Fi HTTP
[ ] Discarded-address counter / room device count
[ ] Scanner list with online/offline status
[ ] Second scanner, to show which room the beacon is in
[ ] Medical device emulation

**Sunday Retro (10 min)**

What went well:
What didn't:
One change for next week:
APOSD check: Pick one module—is it deep or shallow, and what does it leak?

**User Story + Acceptance Criteria:** 
Every card needs both before you move it to Doing. Write the story around the outcome (As a [who], I want [what], so that [why]), not class names or implementation details. Acceptance criteria are the concrete checkboxes that prove the outcome is actually met.

**Definition of Done (DoD):** 
A card isn't Done until it passes all of these:

- Works as specified and handles bad input without crashing
- Has at least one test (or verified hardware/nRF Connect check)
- Small, clear commits on a dev branch (main stays working)
- README / DESIGN.md updated if usage or design changed
- Passed the APOSD red-flags check (no info leakage, pass-through methods, or muddy names)
- Written by hand (no AI-generated code)
