# BLE Privacy & Tracking Research

## Reading List

- [ ] [**Tracking You from a Thousand Miles Away! Turning a Bluetooth Device into an Apple AirTag Without Root Privileges**](https://www.usenix.org/conference/usenixsecurity25/presentation/chen-junming) — Junming Chen, Xiaoyue Ma, Lannan Luo, and Qiang Zeng (*USENIX Security 2025*)
- [ ] [**A Study of MAC Address Randomization in Mobile Devices and When it Fails**](https://petsymposium.org/popets/2017/popets-2017-0054.php) — Jeremy Martin, Travis Mayberry, Collin Donahue, Lucas Foppe, Lamont Brown, Chadwick Riggins, Erik C. Rye, and Dane Brown (*PoPETs 2017*)
- [ ] [**Tracking Anonymized Bluetooth Devices**](https://petsymposium.org/popets/2019/popets-2019-0036.php) — Johannes K. Becker, David Li, and David Starobinski (*PoPETs 2019*)
- [ ] [**Who Can Find My Devices? Security and Privacy of Apple's Crowd-Sourced Bluetooth Location Tracking System**](https://petsymposium.org/popets/2021/popets-2021-0045.php) — Alexander Heinrich, Milan Stute, Tim Kornhuber, and Matthias Hollick (*PoPETs 2021*)
- [ ] [**The Battery Insertion Attack: Is Periodic Pseudo-randomization Sufficient for Beacon Privacy?**](https://petsymposium.org/popets/2025/popets-2025-0037.php) — Liron David, Avinatan Hassidim, Yossi David, and Moti Yung (*PoPETs 2025*)
- [ ] [**PrivacyShield: Relaying BLE Beacons to Counter Unsolicited Tracking**](https://www.usenix.org/conference/usenixsecurity26/presentation/hofhammer) — Florian Hofhammer, Daniele Antonioli, and Mathias Payer (*USENIX Security 2026*)
- [ ] [**Finding Traceability Attacks in the Bluetooth Low Energy Specification and Its Implementations**](https://www.usenix.org/conference/usenixsecurity24/presentation/wu-jianliang) — Jianliang Wu, Patrick Traynor, Dongyan Xu, Dave (Jing) Tian, and Antonio Bianchi (*USENIX Security 2024*)

---

## The 1-Day Security Paper Reading Loop

**Target duration:** ~2 to 2.5 hours per paper (split into a reading block and a synthesis block).

### Stage 1: Structural Triage (20 min)

Read **only** the Title, Abstract, Introduction, Section/Subsection headings, Figures/Diagrams, and Conclusion/Responsible Disclosure. Skip formal proofs and dense tables.

- **Goal:** Map the paper's skeleton before touching implementation details.
- **Checkpoint:** Write a 3-sentence summary answering:
  1. What protocol layer is targeted?
  2. What is the attacker trying to learn or break (or what is the defense countering)?
  3. Did the fix require a spec change, OS patch, or user-side workaround?

### Stage 2: Technical Dissection & Sketching (50–60 min)

Read the Background, Threat Model, Attack/Defense Mechanism, and Evaluation sections. Sketch the packet layout (byte offsets, MAC vs. payload split), state machine, or timing diagram by hand as you go instead of passively highlighting.

- **Goal:** Populate the **8-Point Extraction Card** below:
  1. **Protocol Surface:** Exact fields/mechanisms exploited (e.g., `ADV_IND` payloads, RPA/IRK resolution, EID rotation timers, Find My public-key placement).
  2. **Threat Model:** Passive observer vs. active prober vs. relay; hardware assumptions (e.g., SDR vs. off-the-shelf BLE stack); range and time window.
  3. **Vulnerability / Mechanism:** Step-by-step cause of the leak or how the defense counters it.
  4. **Experimental Setup:** Devices/OSes tested, capture rig used, and metrics measured (e.g., Maximum Tracking Time, latency, hardware cost).
  5. **Outcomes (What Worked):** Concrete numbers and verified attack/defense success rates.
  6. **Failures & Trade-offs (What Didn't Work):** Where detection failed, high noise/false positives, battery or bandwidth overhead, or assumptions that break in crowded environments.
  7. **Patch & Disclosure Status:** What vendors (Apple, Google, Microsoft, Bluetooth SIG) actually patched vs. acknowledged-but-ignored—and whether older devices stay vulnerable.
  8. **Scanner Project Hook:** One specific parser rule, signal metric, or experiment to test on your own hardware.

### Stage 3: Adversarial & Hardware Audit (30 min)

Skim any formal verification or probability sections (e.g., ProVerif reachability or timing-distribution proofs) for **inputs and conclusions**, not line-by-line derivations.

- **Hardware check:** Ask *"What capture stack did the authors use (e.g., HackRF SDR, Linux BlueZ, ESP32), and what packet fields can my BLE controller actually see vs. what gets stripped by firmware?"*
- **Recall test:** Close the PDF and write a **5-sentence "explain it to a peer" recap** from memory. Re-read only the paragraphs where you stall for 5 minutes.

### Stage 4: Loop Closure & Cross-Link (15 min)

- **Backlog:** Log 1–2 concrete engineering ideas or verification questions into your project backlog.
- **Cross-paper link:** Note one way today's paper validates, extends, or breaks a previous paper's assumptions.

---

## Reusable 8-Point Extraction Card Template

```markdown
### [Paper Short Title] (Year)

- **3-Sentence Triage Summary:**
- **1. Protocol Surface:**
- **2. Threat Model:**
- **3. Vulnerability / Mechanism:**
- **4. Experimental Setup:**
- **5. Outcomes (What Worked):**
- **6. Failures & Trade-offs (What Didn't Work):**
- **7. Patch & Disclosure Status:**
- **8. Scanner Project Hook:**
- **Hardware Audit (Controller Constraints):**
- **5-Sentence Recall Recap:**
- **Cross-Paper Link:**
