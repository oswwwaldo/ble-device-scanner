<!-- 

**Why it works:** your project already has things with state and behavior, which is exactly what classes model. A tracked volunteer has an address, a status, and a last-seen time, and it changes state when new readings come in. It's also a natural fit for more than just class diagrams. Your `UNKNOWN → PRESENT → GONE → PRESENT` flow is a textbook **state diagram**, and the path from scanner to serial to server to browser is a clean **sequence diagram**. You'd get to practice three UML types on one small project.

**The caveat:** keep it lean on the Pico. MicroPython runs on limited memory, so a few small, focused classes beat a deep inheritance tree. And watch the scope creep: classes should make the MVP cleaner, not become their own side quest.

**Classes to consider (pick and trim):**

- **TrackedDevice:** the enrolled volunteer. Holds the address, label ("Volunteer A"), current state and last-seen time. This is the heart of step 4, and it runs on your laptop with no hardware.
- **PresenceTracker:** takes in readings, applies the timeout and the two RSSI thresholds, and reports when a state changes. You'll need to decide whether this logic belongs here or inside TrackedDevice. That's a good design question to think through.
- **Scanner:** wraps the aioble scanning so the rest of your code never touches the radio directly. It's your "radio vs. brain" split as a class. 
- **Beacon:** wraps advertising on the other Pico. Small, but good practice.
- **EventReporter:** sends state changes out. You could start with a serial version and later add a Wi-Fi version behind the same interface. That's where you'd practice **inheritance or interfaces**, since step 6 becomes swapping one class for another.
- **Laptop side:** something like a SerialReader and an EventStore that the Flask routes read from.

**Suggested order:** draw the state diagram first, since it's the simplest and clarifies your logic. Then sketch the class diagram with just names, attributes and arrows, no methods yet. Bring it back and I'll poke holes in it. -->




<!-- Beacon: advertises as VOL-A, non-connectable, and keeps the same address across reboots. Verify with nRF Connect.
Scanner prints every address and RSSI it sees.
Filter to the enrolled address.
Gone/back state machine, printing only.
Laptop dashboard over USB serial. This is the MVP.
Then, only if there's time: switch to Wi-Fi HTTP, add the discarded-address counter and the room device count. -->