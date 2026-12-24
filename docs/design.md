# Design: [Project name]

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