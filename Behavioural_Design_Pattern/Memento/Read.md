# Memento Design Pattern

The **Memento** is a behavioral design pattern that captures and stores an object's internal state so it can be restored later without exposing the object's implementation details.

It is commonly used to implement undo and redo functionality, checkpoints, rollback, and state history.

## Intent

- Save an object's state at a specific point in time.
- Restore a previous state without violating encapsulation.
- Support undo, redo, rollback, and checkpoint functionality.
- Keep state-management logic separate from the object whose state is saved.

## Problem

An object may change state as a result of user actions or business operations. Users may need to undo or restore earlier versions of that state.

For example, an editor may need to restore:

- Previous text content.
- Cursor position.
- Formatting settings.
- Selected items.
- Document metadata.

Allowing another object to read or modify the internal state directly exposes implementation details and weakens encapsulation.

The following diagram represents the problem before applying the Memento pattern, where state changes are performed without a dedicated state snapshot mechanism:

![Events before applying the Memento pattern](events_before_memento.png)

## Solution

The Memento pattern introduces a snapshot object that stores the Originator's state.

The Originator creates a Memento containing its current state and can later restore itself from that Memento. A Caretaker stores and manages Mementos but does not inspect or modify their internal state.

The stored state remains encapsulated inside the Memento and is accessible only to the Originator that created it.

![Memento state management](memento_state.png)

## Components

### 1. Originator

Creates a Memento containing its current state and restores its state from a Memento.

The Originator owns the business state and knows how to serialize and restore it.

### 2. Memento

Stores a snapshot of the Originator's state. It protects the state from direct access by the Caretaker.

### 3. Caretaker

Stores and manages Mementos. It may maintain a history stack for undo and redo operations, but it does not modify the snapshot contents.

### 4. Client

Requests snapshots from the Originator and gives them to the Caretaker for storage. The Client may later ask the Originator to restore a selected snapshot.

## Typical Flow

1. The Originator contains its current state.
2. The Caretaker asks the Originator to create a Memento.
3. The Originator stores its state in the Memento.
4. The Caretaker stores the Memento in a history collection.
5. The Originator changes its state.
6. The Client requests a restore operation.
7. The Caretaker provides the required Memento.
8. The Originator restores its state from the Memento.

```text
Originator -- creates --> Memento
      ^                    |
      |                    | stored by
      |                    v
      +------------- Caretaker
```

## Undo and Redo

A Caretaker can maintain separate history structures for undo and redo operations:

```text
Undo history: [State 1] [State 2] [State 3]
                           ^
                      Current state

Redo history: [State 4] [State 5]
```

When the user performs an undo operation:

1. The current state is moved to the redo history.
2. The latest state from the undo history is restored.

When the user performs a redo operation:

1. The current state is moved back to the undo history.
2. The next state from the redo history is restored.

## Example: Text Editor

A text editor can use the Memento pattern as follows:

- `Editor` acts as the Originator.
- `EditorMemento` stores the document state.
- `History` acts as the Caretaker.
- The user interface acts as the Client.

The editor saves a Memento before a change is applied. If the user selects Undo, the History provides the previous Memento and the Editor restores it.

## Benefits

- Preserves encapsulation while supporting state restoration.
- Makes undo and redo functionality easier to implement.
- Separates state history management from business logic.
- Supports checkpoints and rollback.
- Allows multiple snapshots to be stored.
- Keeps the Caretaker independent of the Originator's internal state structure.

## Trade-offs

- Storing many snapshots can consume significant memory.
- Creating deep copies of complex state can be expensive.
- State history may require cleanup or a maximum size.
- Mementos can become difficult to manage when the Originator's state is very large.
- Serialization and compatibility require care when snapshots are persisted.

## When to Use

Use the Memento pattern when:

- Undo and redo operations are required.
- State must be restored after a failed operation.
- Checkpoints or rollback are needed.
- The object's internal state should remain encapsulated.
- A history of state transitions must be maintained.

## When to Avoid

Avoid the pattern when:

- The state is small and can be safely restored through a simpler method.
- Snapshot storage would consume excessive memory.
- The application does not require rollback or state history.
- State restoration can be represented more efficiently as a sequence of reversible commands.

## Memento vs Command

- **Memento:** Stores snapshots of state so the object can be restored later.
- **Command:** Stores operations so they can be executed, queued, logged, or undone.
- A robust undo system may combine both patterns: Commands describe actions while Mementos store state checkpoints.

## Summary

The Memento pattern captures an object's state without exposing its internal implementation. The `events_before_memento.png` image illustrates state changes without a snapshot mechanism, while `memento_state.png` illustrates how Originator state can be captured and restored through Mementos managed by a Caretaker.


![Memento Class Diagram ](memento_class_diagram.svg)