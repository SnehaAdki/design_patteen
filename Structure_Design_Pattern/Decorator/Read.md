# Decorator Design Pattern

The **Decorator** is a structural design pattern that dynamically adds responsibilities or behavior to an object without modifying its original class.

It wraps an object with another object that implements the same interface. The decorator delegates existing operations to the wrapped object and can add behavior before or after those operations.

## Intent

- Add new behavior to an object at runtime.
- Extend functionality without modifying existing source code.
- Follow the Open/Closed Principle.
- Avoid creating many subclasses for every combination of optional features.
- Allow multiple behaviors to be combined through nested decorators.

## Problem

An existing class may provide the required core functionality, but some objects may need additional behavior. Modifying the original class can be risky when:

- The class belongs to a third-party library.
- The class is already used by many parts of the application.
- Different objects need different combinations of features.
- Subclassing would create a large inheritance hierarchy.

## Solution

The Decorator wraps the original object and exposes the same interface. From the client's perspective, the decorator can be used wherever the original object is expected.

The decorator can then:

1. Delegate the original behavior to the wrapped object.
2. Add behavior before the delegated operation.
3. Add behavior after the delegated operation.
4. Replace or extend the original behavior when required.

![Decorator](decorator.png)

## Components

### 1. Component

Defines the common interface for both the original object and its decorators.

### 2. Concrete Component

Provides the base functionality that can be extended.

### 3. Decorator

Maintains a reference to a Component and implements the same interface.

### 4. Concrete Decorator

Adds a specific responsibility or feature while optionally delegating existing behavior to the wrapped component.

### 5. Client

Uses the Component interface and does not need to know whether it is interacting with the original object or a decorator.

![Decorator Class Diagram](decorator_class_diagram.svg)

## Example: Coffee Machine

In the coffee machine example:

- `CoffeeMachine` is the Component interface.
- `BasicCoffeeMachine` is the Concrete Component.
- `EnhancedCoffeeMachine` is the Decorator.
- `EnhancedCoffeeMachine` wraps a `BasicCoffeeMachine` and adds `make_milk_coffee()` behavior.

The enhanced machine can reuse the basic machine's coffee-making operations while providing additional functionality.

## Decorator Composition

Decorators can be stacked to combine multiple optional behaviors:

```text
Concrete Component
        ↓
Decorator A
        ↓
Decorator B
        ↓
Client
```

For example, a coffee object could be wrapped with decorators for milk, sugar, whipped cream, and flavoring without creating a separate class for every combination.

## Benefits

- Adds behavior without modifying the original class.
- Supports runtime behavior composition.
- Reduces the need for subclassing.
- Allows multiple decorators to be combined.
- Keeps each additional behavior focused and reusable.
- Supports the Open/Closed Principle.
- Works well when features are optional or independently combinable.

## Trade-offs

- Creates additional objects and classes.
- Multiple nested decorators can make debugging more difficult.
- The order of decorators may affect the final behavior.
- Clients may need to understand the component interface to use decorators correctly.
- A decorator can make the object structure harder to inspect.

## Decorator vs Inheritance

- **Inheritance** adds behavior statically through a subclass.
- **Decorator** adds behavior dynamically through composition.
- Inheritance can lead to a large class hierarchy when features vary independently.
- Decorators allow features to be combined at runtime without creating a subclass for every combination.

## When to Use

Use the Decorator pattern when:

- Behavior must be added dynamically.
- Different objects require different combinations of features.
- The original class should remain unchanged.
- Subclassing would create too many classes.
- Additional behavior can be represented as separate, composable responsibilities.

## Summary

The Decorator pattern extends an object's behavior through composition rather than inheritance. By wrapping objects that share a common interface, it provides a flexible way to add, combine, or modify responsibilities without changing existing code.
