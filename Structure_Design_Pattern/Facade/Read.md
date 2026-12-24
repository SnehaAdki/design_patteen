# Facade Design Pattern

The **Facade** is a structural design pattern that provides a simple, high-level interface to a complex subsystem.

It hides unnecessary implementation details and gives the client a convenient way to perform common operations without directly coordinating multiple subsystem classes.

## Intent

- Provide a simple interface to complex functionality.
- Reduce the client's dependency on subsystem classes.
- Encapsulate common workflows in one place.
- Simplify client code without removing the underlying subsystem.
- Improve readability and maintainability.

## Problem

A subsystem may contain several classes with detailed APIs and ordering requirements. If the client interacts with these classes directly, it must understand:

- Which objects to create.
- Which methods to call.
- The order in which operations must be performed.
- How data should be transferred between subsystem objects.
- How resources, caching, or persistence should be managed.

This creates tight coupling between the client and the subsystem implementation.

## Solution

The Facade introduces a dedicated class that coordinates the subsystem classes and exposes only the operations required by the client.

The client interacts with the Facade instead of directly accessing the subsystem. The Facade delegates work to the appropriate subsystem objects and can coordinate multiple operations into one meaningful workflow.

## Components

### 1. Facade

Provides the simplified, high-level interface used by the client. It coordinates calls to one or more subsystem classes.

### 2. Subsystem Classes

Provide the detailed functionality required by the application. They do not need to know about the Facade.

### 3. Client

Uses the Facade for common operations and remains decoupled from subsystem implementation details.

## Example: User Repository

In the example implementation:

- `UserRepository` is the Facade.
- `ComplexSystemStorage` is the subsystem class.
- `User` is the data model.
- The client calls `save()` and `find_first()` on `UserRepository`.

The client does not need to know how the storage cache is updated, which key is used, or when the data is committed.

```text
Client
  |
  v
UserRepository (Facade)
  |
  v
ComplexSystemStorage (Subsystem)
```

## Benefits

- Simplifies the client interface.
- Reduces coupling between clients and subsystem classes.
- Encapsulates complex workflows.
- Centralizes coordination logic.
- Makes common operations easier to discover and use.
- Allows the subsystem implementation to change with less impact on clients.
- Can provide a clear entry point into a larger module or service.

## Trade-offs

- The Facade can become too large if it contains excessive business logic.
- Some advanced subsystem functionality may still require direct access.
- Adding a Facade introduces another layer of abstraction.
- A poorly designed Facade may become a God object with too many responsibilities.

## Facade and Subsystem Access

A Facade does not necessarily prevent clients from accessing subsystem classes directly. It provides a convenient interface for common workflows while allowing advanced clients to use the subsystem when they need specialized behavior.

## When to Use

Use the Facade pattern when:

- A subsystem is complex or difficult to use directly.
- Clients repeatedly perform the same sequence of operations.
- You want to reduce coupling to implementation details.
- A module needs a clear public entry point.
- You want to provide a stable API over a changing subsystem.
- A third-party library needs a simpler application-specific interface.

## Facade vs Adapter

- **Facade:** Simplifies access to a subsystem that may already have a compatible interface.
- **Adapter:** Converts an incompatible interface into the interface expected by the client.

## Summary

The Facade pattern provides a simple interface over complex functionality. It coordinates subsystem operations, hides unnecessary details, and allows clients to focus on their business tasks instead of implementation-specific work.


## As per the exmaple below is the class diagram
![Class Diagram of the Example Implemented with Facde](facade.svg)
