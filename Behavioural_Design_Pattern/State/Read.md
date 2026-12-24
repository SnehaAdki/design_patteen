# State Design Pattern

The **State** is a behavioral design pattern that allows an object to change its behavior when its internal state changes. From the client's perspective, the object appears to change its class at runtime.

The object's behavior is delegated to a state object, and each state represents a valid condition in which the object can operate.

## Intent

- Encapsulate state-specific behavior in separate classes.
- Change an object's behavior when its internal state changes.
- Replace large conditional statements with state objects.
- Make valid states and transitions explicit.
- Keep state transition logic organized and maintainable.

## Problem

An object may behave differently depending on its current state. A simple implementation often uses a large `if`, `elif`, or `switch` statement:

```python
if state == "draft":
    handle_draft()
elif state == "published":
    handle_published()
elif state == "archived":
    handle_archived()
```

As more states and operations are added, the conditional logic becomes difficult to understand, test, and modify. State-specific behavior becomes mixed together in one class.

## Solution

The State pattern extracts each state into a separate class. The main object, called the **Context**, maintains a reference to the current State and delegates state-dependent operations to it.

A state may also transition the Context to another valid state after handling an operation.

![State pattern example](state_example.png)

The diagram illustrates how an object operates within a finite set of predefined states. The Context delegates its behavior to the current state instead of implementing every state-specific rule itself.

## Components

### 1. Context

The object whose behavior changes. It stores the current State and delegates operations to it.

### 2. State

Defines the common interface for all state-specific behavior.

### 3. Concrete States

Implement behavior for a particular state. A Concrete State may also trigger a transition to another state.

### 4. Client

Creates or configures the Context and may request operations that cause state changes.

## Typical Flow

1. The Client creates a Context.
2. The Context is assigned an initial State.
3. The Client requests an operation from the Context.
4. The Context delegates the operation to the current State.
5. The current State performs state-specific behavior.
6. The State may update the Context to a new valid State.
7. Future operations use the new state's behavior.

```text
Client
  |
  v
Context ---- delegates to ----> Current State
  ^                              |
  |                              |
  +-------- state transition ----+
```

## Example: Order Lifecycle

An order may move through a finite set of states:

```text
Pending --> Confirmed --> Shipped --> Delivered
   |           |
   v           v
Cancelled   Cancelled
```

Each state can define different behavior:

- `PendingState` allows confirmation or cancellation.
- `ConfirmedState` allows shipping or cancellation.
- `ShippedState` allows delivery tracking but not cancellation.
- `DeliveredState` marks the order as complete.
- `CancelledState` prevents further shipment operations.

The `Order` acts as the Context, while the lifecycle classes act as Concrete States.

## Finite State Behavior

The State pattern is useful when an object can exist in a finite number of well-defined states. Each state should define:

- Which operations are allowed.
- How the object responds to each operation.
- Which transitions are valid.
- What happens when an unsupported operation is requested.

This keeps invalid transitions from being scattered throughout the application.

## Benefits

- Removes large conditional blocks from the Context.
- Encapsulates state-specific behavior.
- Makes state transitions explicit.
- Makes individual states easier to test.
- Supports adding new states with limited impact on existing code.
- Improves readability when behavior varies significantly by state.
- Keeps the Context focused on coordination rather than state-specific rules.

## Trade-offs

- Adds a class for each significant state.
- Can increase the number of objects and files in the application.
- State transition logic may become difficult to follow if distributed across many states.
- May be excessive when there are only a few simple conditions.
- Shared state and transition rules require careful design.

## State Transitions

State transitions can be managed in two common ways:

### Context-Managed Transitions

The Context decides which state comes next. This centralizes transition logic but may make the Context more complex.

### State-Managed Transitions

A Concrete State changes the Context directly after handling an operation. This keeps transitions close to state behavior but couples states to the Context.

## State vs Strategy

- **State:** The object's behavior changes based on its current internal state, and states often control transitions.
- **Strategy:** The client usually selects an algorithm or behavior, and the strategy does not normally manage the Context's lifecycle.
- State represents a lifecycle or condition; Strategy represents a replaceable algorithm.

## When to Use

Use the State pattern when:

- An object's behavior changes significantly based on its current state.
- The object has a finite set of well-defined states.
- Conditional state logic is becoming large or repetitive.
- State transitions need to be explicit and controlled.
- New states may be added over time.
- State-specific behavior should be independently testable.

## When to Avoid

Avoid the State pattern when:

- There are only one or two simple conditions.
- State behavior is small and unlikely to change.
- Adding multiple classes would create more complexity than the conditional logic.
- The object does not have meaningful state transitions.

## Summary

The State pattern encapsulates state-dependent behavior in separate objects. A Context delegates operations to its current State and changes that State when a valid transition occurs. The `state_example.png` diagram demonstrates how finite states can replace complex conditional behavior.


![State diagram of the implementation](state_implementation_class_diagram.svg)
