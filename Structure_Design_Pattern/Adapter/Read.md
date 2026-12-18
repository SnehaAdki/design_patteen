# Adapter Design Pattern

The **Adapter** is a structural design pattern that allows objects with incompatible interfaces to work together. It acts as a bridge between the interface expected by the client and the interface provided by an existing class.

## Intent

- Convert the interface of an existing class into the interface expected by the client.
- Reuse an existing class without modifying its source code.
- Isolate compatibility logic from the client code.

## Problem

A client may need to use a class whose interface does not match the interface the client expects. This commonly occurs when:

- Integrating a third-party library.
- Working with legacy code.
- Reusing a class from another system.
- Connecting components designed by different teams.

Directly modifying the existing class may be unsafe, impossible, or undesirable because other parts of the application already depend on it.

## Solution

The Adapter wraps the incompatible object and translates the client's requests into a format that the existing object understands. The client communicates through the expected interface and remains independent of the adaptee's implementation details.

The Adapter can translate:

- Method names and parameters.
- Data structures.
- Data formats.
- Return values.
- Error-handling behavior.

## Components

### 1. Target Interface

Defines the interface that the client expects to use.

### 2. Client

Uses the Target Interface and remains unaware of the incompatible class.

### 3. Adapter

Implements the Target Interface and translates client requests for the Adaptee.

### 4. Adaptee

The existing class or third-party component with the incompatible interface.

## Example

Suppose an application expects a `PaymentProcessor` interface, but a third-party payment service exposes different method names and data formats. A `PaymentAdapter` can translate the application's requests into the format required by the third-party service without changing either the client or the third-party code.

## Benefits

- Promotes reuse of existing classes.
- Enables integration with third-party and legacy systems.
- Keeps compatibility logic in one place.
- Reduces coupling between the client and adaptee.
- Follows the Open/Closed Principle by extending compatibility without modifying existing code.

## Trade-offs

- Adds an additional layer of abstraction.
- Can make the design more complex when overused.
- Poorly designed adapters may hide important differences between interfaces.
- Multiple adapters may be required when several incompatible interfaces exist.

## Types of Adapter

- **Object Adapter:** Uses composition to wrap the adaptee.
- **Class Adapter:** Uses inheritance to adapt the adaptee, where the programming language supports multiple inheritance.

## When to Use

Use the Adapter pattern when an existing class provides useful functionality but does not expose the interface required by the client, especially when modifying the existing class is not practical or allowed.


## As per the exmaple below is the class diagram
![Adapter Class Diagram](adapter.svg)