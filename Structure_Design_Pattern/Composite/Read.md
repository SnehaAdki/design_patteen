# Composite Design Pattern

The **Composite** is a structural design pattern that lets clients treat individual objects and groups of objects uniformly.

It organizes objects into a tree structure so that both a single object and a collection of objects can be handled through the same interface.

## Intent

- Represent part-whole hierarchies as tree structures.
- Treat individual objects and groups of objects uniformly.
- Allow operations to be applied recursively to nested objects.
- Simplify client code by hiding the difference between leaves and composites.

## Problem

Some domains naturally contain hierarchical relationships. For example:

- A computer contains individual components and groups of components.
- A file system contains files and directories.
- An organization contains employees and departments.
- A graphical design contains individual shapes and groups of shapes.

Without the Composite pattern, the client must determine whether it is working with an individual object or a collection before performing an operation. This creates conditional logic and makes the code harder to extend.

## Solution

The Composite pattern defines a common component abstraction for both individual objects and collections of objects.

- A **Leaf** represents an individual object that does not contain children.
- A **Composite** represents a group that contains other components.
- The **Client** uses the common component interface without depending on the concrete object type.

Operations on a composite are usually delegated recursively to its children.

![Composite example](Composite.png)

## Components

### 1. Component

Defines the common operations that can be used by both leaves and composites.

Typical operations include:

- `get_price()`
- `calculate_size()`
- `render()`
- `display()`
- `add()` and `remove()` where appropriate

### 2. Leaf

Represents an individual object in the tree. A leaf does not contain child components.

In the equipment example, `Equipment` acts as a leaf.

### 3. Composite

Represents a container that can hold leaves and other composites. It forwards operations to its children and combines their results.

In the equipment example, `Composite` represents groups such as a computer or memory module.

### 4. Client

Uses the common component interface and does not need to know whether it is operating on a leaf or a composite.

![Composite Class Diagram](composite_class_diagram.svg)

## Example: Equipment Hierarchy

A computer can contain individual components such as a processor and hard drive. It can also contain a nested memory group containing ROM and RAM.

```text
Computer
├── Processor
├── Hard Drive
└── Memory
    ├── ROM
    └── RAM
```

The price of the computer is calculated by recursively adding the prices of all child components.

## Benefits

- Represents hierarchical structures naturally.
- Allows leaves and composites to be treated uniformly.
- Reduces conditional logic in client code.
- Supports recursive operations on nested objects.
- Makes it easier to add new leaf or composite types.
- Encapsulates tree traversal and aggregation logic.

## Trade-offs

- The common component interface may become too general.
- It can be difficult to restrict which components may be added to a composite.
- Debugging deeply nested structures can be more difficult.
- Simple object relationships may not require the additional abstraction.

## When to Use

Use the Composite pattern when:

- The domain naturally forms a tree structure.
- Individual objects and groups should be treated uniformly.
- Operations must be applied recursively.
- The client should not depend on the internal structure of the hierarchy.
- New leaf and composite types may be added over time.

## Summary

The Composite pattern lets an application work with individual objects and collections through the same interface. It is useful for representing part-whole hierarchies and performing recursive operations over tree structures.
