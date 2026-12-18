# Factory Method Design Pattern

The **Factory Method** is a creational design pattern that encapsulates object creation. It allows a system to create objects without tightly coupling the client to their concrete implementations.

## Purpose

The Factory Method is useful when requirements change frequently and object creation logic may need to be updated or refactored.

It separates:

- Object creation from object usage.
- The client from the concrete implementation.
- The creation logic from the business logic.

## When to Use the Factory Method

### 1. Frequently Changing Requirements

Use the Factory Method when new implementations or functionalities may be added regularly.

The client does not need to be modified whenever a new implementation is introduced.

### 2. Dynamic Switching

The Factory Method allows the application to select an implementation dynamically based on requirements.

For example, the application may switch between different database connections without changing the code that uses the connection.

### 3. Separation of Concerns

The Factory Method separates:

- The creation of objects.
- The usage of objects.

This keeps the client code focused on using the object rather than creating it.

## Key Benefits

- Hides object-creation logic from the client.
- Reduces tight coupling between the client and concrete classes.
- Supports multiple implementations through a common interface.
- Removes object-creation responsibility from the client.
- Makes the code easier to extend when new implementations are added.
- Helps accommodate frequent requirement changes.

![Factory Method overview](image.png)

Through a common interface, the client communicates with different database implementations. The factory creates the appropriate implementation when required.

## Components

### 1. Interface or Abstract Class

Defines the common functionality that all implementations must provide.

### 2. Concrete Implementations

Implement the interface or abstract class and provide specific behavior.

Examples may include different database, logging, or network implementations.

### 3. Factory Class or Factory Method

Creates and returns the appropriate concrete implementation based on the requirements.

## General Flow

1. The client requests an object through the factory.
2. The factory determines which implementation is required.
3. The factory creates the appropriate concrete object.
4. The client uses the object through the common interface.

## As per the exmaple below is the class diagram
![Class Diagram of the Example Implemented](class_diagram.svg)