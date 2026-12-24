# Mediator Design Pattern

The **Mediator** is a behavioral design pattern that encapsulates communication between a group of objects inside a central mediator object.

Instead of allowing objects to communicate directly with one another, each object communicates through the Mediator. This reduces direct dependencies and keeps collaboration logic in one place.

## Intent

- Centralize communication between related objects.
- Reduce many-to-many dependencies between collaborating objects.
- Allow components to communicate without knowing one another directly.
- Keep interaction and coordination logic out of individual components.
- Make components easier to reuse, test, and change independently.

## Problem

When multiple objects communicate directly, each object can become dependent on many other objects. As the number of components grows, the communication structure becomes difficult to understand and maintain.

This can result in:

- A large number of direct references.
- Tight coupling between components.
- Business rules spread across many classes.
- Difficult testing and debugging.
- Changes in one component affecting many others.

The following diagram represents the **before** design, where components communicate directly with one another:

![Before applying the Mediator pattern](before_mediator.png)

## Solution

The Mediator introduces a central object that coordinates communication between the participating components.

The components, often called **Colleagues**, no longer communicate directly. They notify the Mediator about events or requests, and the Mediator decides which components should respond.

The following diagram represents the **after** design, where all communication is coordinated by the Mediator:

![After applying the Mediator pattern](after_mediator.png)

## Components

### 1. Mediator

Defines the interface for communication between Colleague objects.

### 2. Concrete Mediator

Implements the coordination logic and knows how Colleagues should interact.

### 3. Colleague

Represents a component that communicates with other components through the Mediator rather than directly.

### 4. Concrete Colleagues

Implement specific component behavior and keep a reference to the Mediator when necessary.

### 5. Client

Creates the Mediator and Colleagues, then configures their collaboration.

## Typical Flow

1. The Client creates the Concrete Mediator.
2. The Client creates and registers the Colleagues.
3. A Colleague detects an event or receives a request.
4. The Colleague notifies the Mediator.
5. The Mediator coordinates the required response.
6. The Mediator sends instructions to one or more Colleagues.

```text
Colleague A ----\
                 \
                  v
              Mediator
                  ^
                 /
Colleague B ----/
```

## Example: Air Traffic Control

Airplanes should not communicate directly with every other airplane near an airport. Instead:

- Each airplane communicates with Air Traffic Control.
- Air Traffic Control coordinates landing, takeoff, and runway access.
- The airplanes do not need to know the details of other airplanes.

The same structure can be used for:

- Chat room participants.
- User interface controls.
- Workflow components.
- Distributed service coordination.
- Event-driven application modules.

## Before and After Comparison

| Aspect | Before Mediator | After Mediator |
|---|---|---|
| Communication | Components communicate directly | Components communicate through the Mediator |
| Dependencies | Many-to-many | Mostly one-to-mediator |
| Coordination logic | Distributed across components | Centralized in the Mediator |
| Change impact | Changes may affect many components | Changes are often localized to the Mediator or one Colleague |
| Testing | Requires many collaborating objects | Colleagues can be tested with a test Mediator |

## Benefits

- Reduces coupling between collaborating objects.
- Centralizes complex communication logic.
- Simplifies individual Colleague classes.
- Makes collaboration behavior easier to test.
- Allows Colleagues to be reused independently.
- Helps prevent a network of direct object references.
- Makes changes to interaction rules easier to manage.

## Trade-offs

- The Mediator can become overly complex.
- Too much business logic in one Mediator may create a God object.
- Centralized coordination can reduce the autonomy of individual components.
- Debugging may require tracing communication through the Mediator.
- Additional interfaces and registration logic may be required.

## When to Use

Use the Mediator pattern when:

- Many objects communicate with one another.
- Direct dependencies form a complex network.
- Collaboration logic is distributed across multiple classes.
- Components should be reusable or independently testable.
- Communication rules change frequently.
- A central coordination point makes the workflow easier to understand.

## Mediator vs Observer

- **Mediator:** Coordinates communication and usually contains collaboration logic.
- **Observer:** Notifies multiple subscribers about a state change or event.
- A Mediator may use an Observer mechanism internally, but its primary responsibility is coordinating interactions between components.

## Summary

The Mediator pattern replaces direct communication between multiple objects with communication through a central coordinator. The `before_mediator.png` diagram shows tightly coupled direct communication, while the `after_mediator.png` diagram shows how a Mediator reduces dependencies and centralizes coordination logic.


![Diagram w.r.t to the Mediator Design Pattern](mediator_dp.svg)