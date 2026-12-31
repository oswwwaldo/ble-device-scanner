# Design: PROJECT_NAME

<!--
How to use this file
1. Replace every ALL_CAPS placeholder.
2. Delete each comment once you have answered it.
3. You are done when a developer who has never met you could build from this
   file without asking a question.
-->

**Problem:** WHO_HAS_WHAT_PROBLEM

**Status:** Draft

## Requirements

<!--
List what the client asked for, one request per row, in plain words.
Fill in the last column at the end. An empty cell is a request you haven't
designed for yet.
-->

| # | Request | Handled by |
| --- | --- | --- |
| R1 | YOUR_REQUEST | `CLASS_NAME.METHOD_NAME()` |

## 1. Class diagram

<!--
Preview at https://mermaid.live. GitHub also renders this block.

Conventions
- Attribute:      -_name: Type      (non-public names start with an underscore)
- Method:         +name(arg: Type) ReturnType     (no arrow before the return type)
- Visibility:     + public, - non-public
- Read-only:      list both -_status and +status, and explain it in section 2
- A --> B : label    A keeps a reference to B
- A ..> B : label    A uses B but does not store it
-->

```mermaid
classDiagram
    class CoordinatorName {
        -_things: list[ThingName]
        +add_thing(thing: ThingName) None
        +open_things() list[ThingName]
    }

    class ThingName {
        +name: str
        -_status: StatusName
        +status: StatusName
        +finish() None
    }

    class StatusName {
        <<enumeration>>
        FIRST_STATUS
        LAST_STATUS
    }

    CoordinatorName --> ThingName : holds many
    ThingName --> StatusName : has one
```

## 2. Classes

<!--
Copy this block for each class in the diagram. "Nothing, it only holds facts"
is a fine answer for "Can do", and "none" is fine for the last three.
-->

### `CLASS_NAME`

- **Owns:** DATA_IT_HOLDS
- **Can do:** JOBS_IT_PERFORMS
- **Non-public:**
  - `_ATTRIBUTE`: WHAT_BREAKS_IF_ANY_CODE_CAN_CHANGE_IT <!-- Give a specific bad outcome, with example values. -->
- **Read-only:** `ATTRIBUTE_NAME`, changed only by `METHOD_NAME()`
- **Collections handed back:** `METHOD_NAME()` returns A_NEW_LIST_OR_OTHER <!-- Can the caller change your data through it? -->

## 3. Relationships

<!--
One row for each arrow in the diagram. If you can't name the question an arrow
answers, you may not need the arrow.
- Found by: one step (an attribute or a dictionary key), or a search of a list.
- Reverse question: the same question asked from the other end, and which
  method answers it. Write "never asked" if nobody needs it.
- Kept in sync by: two-way references only. Name the one method that updates
  both sides.
-->

| From | To | Direction | Question it answers | Found by | Reverse question | Kept in sync by |
| --- | --- | --- | --- | --- | --- | --- |
| `CLASS_A` | `CLASS_B` | one-way | YOUR_QUESTION | one step | YOUR_QUESTION, `METHOD_NAME()` | n/a |

## 4. Behavior

### Who coordinates

- **Class:** `CLASS_NAME`
- **Collections it owns:** YOUR_COLLECTIONS

**Rules it enforces**

<!--
Include all three kinds:
- Checks: what must be true before something is allowed.
- Knock-on effects: when one object changes, what else has to change? Cover undoing it too.
- Stored formats: data people type in many ways but you store in one way.
-->

| Rule | Kind | Enforced in |
| --- | --- | --- |
| YOUR_RULE | check | `METHOD_NAME()` |
| WHEN_X_HAPPENS_Y_ALSO_CHANGES | knock-on effect | `METHOD_NAME()` |
| DATA_IS_STORED_AS_FORMAT | stored format | `METHOD_NAME()` |

### Who creates what

| Object created | Created by | Method | Real-world action it mirrors | Checked before it exists |
| --- | --- | --- | --- | --- |
| `CLASS_NAME` | `CLASS_NAME` | `METHOD_NAME()` | YOUR_ACTION | YOUR_CHECK |

### Classes that connect two others

<!-- Write "none" if no class exists mainly to pair two others. -->

- **Class:** `CLASS_NAME`
- **Connects:** `CLASS_A` and `CLASS_B`
- **Data that belongs to the pairing:** YOUR_DATA
- **Why it doesn't belong to either one alone:** YOUR_REASON

### Status changes

- **Class with the status:** `CLASS_NAME`
- **Starting status:** `FIRST_STATUS`
- **Final statuses:** `LAST_STATUS` <!-- Every method is refused from here. -->
- **What "refused" does:** RAISES_WHICH_ERROR_OR_RETURNS_WHAT

<!--
One row per status, one column per method that can change it.
Each cell is the new status, or "refused". Leave no cell empty.
-->

| Current status | `METHOD_ONE()` | `METHOD_TWO()` |
| --- | --- | --- |
| `FIRST_STATUS` | `LAST_STATUS` | refused |
| `LAST_STATUS` | refused | refused |

## 5. Decisions

<!-- Copy this block for each decision. Choosing not to build something counts. -->

### DECISION_TITLE

- **Options:** OPTION_A, OPTION_B
- **Trade-offs:** WHAT_EACH_MAKES_EASIER_OR_HARDER
- **Choice and why:** CHOICE_AND_THE_REQUIREMENT_THAT_SETTLED_IT
- **Cost I accepted, and how the design limits it:** COST_AND_SAFEGUARD

## 6. Open questions

<!-- Anything the requirements leave unclear. Empty this list before you start building. -->

- [ ] YOUR_QUESTION (ask: YOUR_PERSON)