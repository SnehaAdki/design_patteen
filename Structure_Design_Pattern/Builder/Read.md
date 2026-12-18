# Bridge Design Pattern

The **Bridge** is a structural design pattern that separates an abstraction from its implementation so that both can evolve independently.

It is especially useful when a class has multiple independent dimensions of variation. Combining all variations through inheritance can create a large and difficult-to-maintain class hierarchy.

## Problem

Suppose an application has two independent dimensions:

- A type of notification, such as alert or reminder.
- A delivery channel, such as email, SMS, or push notification.

Using inheritance for every combination would require classes such as:

- `EmailAlert`
- `SmsAlert`
- `PushAlert`
- `EmailReminder`
- `SmsReminder`
- `PushReminder`

As more notification types and delivery channels are added, the number of classes grows rapidly. This is often called a **class explosion**.

![Consider below example](scenario.png)

## Solution

The Bridge pattern replaces unnecessary inheritance with composition. It separates the system into two independent hierarchies:

1. **Abstraction:** Defines the high-level operations used by the client.
2. **Implementation:** Defines the low-level operations that perform the actual work.

The abstraction maintains a reference to the implementation and delegates the required operations to it.

![Better Solution](better_solution.png)

## Key Idea

Instead of creating a separate subclass for every possible combination:

- Create separate abstraction and implementation interfaces.
- Create independent implementations for each variation.
- Connect the abstraction to an implementation through composition.
- Allow either hierarchy to change without modifying the other.

## Components

### 1. Abstraction

Defines the high-level interface used by the client and stores a reference to the Implementor.

### 2. Refined Abstraction

Extends or specializes the Abstraction with additional high-level behavior.

### 3. Implementor

Defines the interface for implementation-specific operations.

### 4. Concrete Implementor

Provides a specific implementation of the Implementor interface.

### 5. Client

Works with the Abstraction and does not need to know the concrete implementation details.

## Example

A `Notification` abstraction can use a `MessageSender` implementation:

- `Notification` defines operations such as `send_message()`.
- `EmailSender`, `SmsSender`, and `PushSender` implement message delivery.
- `AlertNotification` and `ReminderNotification` provide different notification behaviors.
- Each notification type can be combined with any supported sender.

This allows new notification types and delivery channels to be added independently.

## Benefits

- Prevents class explosion caused by multiple inheritance dimensions.
- Favors composition over inheritance.
- Allows the abstraction and implementation to evolve independently.
- Reduces coupling between high-level behavior and low-level details.
- Makes it easier to add new abstractions or implementations.
- Improves maintainability and testability.

## Trade-offs

- Introduces additional interfaces and object relationships.
- May be more complex than inheritance for simple use cases.
- Requires careful identification of the independent dimensions of variation.

## When to Use

Use the Bridge pattern when:

- A class has multiple independent dimensions of variation.
- Inheritance would create a large or rigid hierarchy.
- The abstraction and implementation should change independently.
- Different implementations may be selected at runtime.
- You want to replace inheritance with composition.

## Summary

The Bridge pattern separates **what an object does** from **how it does it**. By connecting the abstraction and implementation through composition, it avoids class explosion and creates a more flexible design.

## As per the exmaple below is the class diagram
![Bridge Class Diagram](bridge.svg)
