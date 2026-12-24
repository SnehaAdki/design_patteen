# Observer Design Pattern

The **Observer** is a behavioral design pattern that defines a one-to-many relationship between objects.

When the state of one object changes, called the **Subject**, it automatically notifies all registered dependent objects, called **Observers**.

## Intent

- Define a subscription mechanism between objects.
- Notify multiple objects when a subject changes state.
- Reduce direct coupling between the subject and its dependents.
- Allow observers to subscribe and unsubscribe at runtime.
- Keep state-change notification logic separate from observer-specific behavior.

## Problem

An object may need to notify many other objects whenever its state changes. Without the Observer pattern, the subject may need to maintain direct knowledge of every dependent object and call each one explicitly.

This can lead to:

- Tight coupling between the publisher and subscribers.
- Difficult subscription management.
- Repeated notification code.
- Changes in one observer affecting the subject.
- Complex dependency relationships.

The following diagram represents the **without Observer** design, where the source object directly communicates with each dependent object:

![Without Observer pattern](without_observer.png)

## Solution

The Observer pattern introduces a subscription mechanism between a Subject and multiple Observers.

Observers register with the Subject. When the Subject changes, it notifies the registered observers through a common notification interface.

The Subject does not need to know the concrete implementation details of its observers.

The following diagram represents the **with Observer** design, where observers subscribe to the subject and receive notifications automatically:

![With Observer pattern](with_observer.png)

## Components

### 1. Subject

Maintains the current state and a collection of registered observers. It provides operations to subscribe, unsubscribe, and notify observers.

### 2. Observer

Defines the common notification interface that observers must implement.

### 3. Concrete Subject

Stores the actual state and notifies observers when that state changes.

### 4. Concrete Observer

Implements the Observer interface and updates its behavior when it receives a notification.

### 5. Client

Creates the Subject and Observers, then registers the Observers with the Subject.

## Typical Flow

1. The Client creates a Subject.
2. The Client creates one or more Observers.
3. Observers subscribe to the Subject.
4. The Subject changes its state.
5. The Subject notifies every registered Observer.
6. Each Observer reacts to the notification.
7. An Observer can unsubscribe when it no longer needs updates.

```text
Observer A ----\
Observer B ----- Subject: state changes
Observer C ----/          |
                          v
                    notify observers
```

## Example: News Subscription

A news publisher can act as the Subject, while subscribers act as Observers:

- The publisher maintains a list of subscribers.
- A subscriber registers to receive updates.
- When a new article is published, the publisher notifies all subscribers.
- Each subscriber decides how to display or process the article.

Other examples include:

- Event handling in user interfaces.
- Stock price notifications.
- Messaging and notification systems.
- Model-view updates.
- Monitoring and alerting systems.
- Cache invalidation.

## Push and Pull Models

### Push Model

The Subject sends the changed data directly to the Observers in the notification call.

```python
observer.update(new_value)
```

### Pull Model

The Subject only notifies the Observers. Each Observer requests the data it needs from the Subject.

```python
observer.update()
current_value = subject.get_state()
```

The push model is simple, while the pull model can reduce unnecessary data transfer and give Observers more control.

## Before and After Comparison

| Aspect | Without Observer | With Observer |
|---|---|---|
| Communication | Direct calls to every dependent | Notification through a subscription mechanism |
| Relationship | Multiple direct dependencies | One-to-many subject-observer relationship |
| Subscription | Usually hardcoded | Dynamic subscribe and unsubscribe |
| Coupling | Subject knows concrete dependents | Subject depends on an Observer interface |
| Change impact | Changes may affect many classes | Observers can change independently |

## Benefits

- Supports one-to-many communication.
- Reduces coupling between the Subject and Observers.
- Allows observers to subscribe and unsubscribe dynamically.
- Supports multiple independent observers.
- Makes event-driven behavior easier to implement.
- Allows new observer types to be added without modifying the Subject.
- Separates state management from reaction logic.

## Trade-offs

- Notifications may occur in an unexpected order.
- A large number of observers can affect performance.
- Forgotten subscriptions can cause memory leaks.
- Circular notification chains can lead to recursion or repeated updates.
- Debugging event-driven behavior can be difficult.
- Observers may receive updates after the relevant state has changed again.

## When to Use

Use the Observer pattern when:

- Multiple objects need to react to changes in one object.
- Subscribers should be added or removed at runtime.
- The subject should not depend on concrete observer classes.
- An event-driven or publish-subscribe workflow is required.
- Different observers need different reactions to the same event.

## Observer vs Mediator

- **Observer:** Broadcasts state changes or events to registered subscribers.
- **Mediator:** Coordinates interactions and collaboration between multiple components.
- An Observer usually represents one subject notifying many observers.
- A Mediator generally contains more explicit coordination logic between colleagues.

## Summary

The Observer pattern establishes a one-to-many subscription relationship. The `without_observer.png` diagram shows direct dependencies between a source and its dependents, while `with_observer.png` shows how a Subject can notify loosely coupled Observers through a common subscription mechanism.


![Class diagram of Observer](class_diagram_observer.svg)