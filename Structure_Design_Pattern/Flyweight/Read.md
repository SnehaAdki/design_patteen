# Flyweight Design Pattern

The **Flyweight** is a structural design pattern that reduces memory usage by sharing common object data instead of storing duplicate copies of that data in every object.

It is useful when an application creates a large number of similar objects and memory consumption becomes a concern.

## Intent

- Reduce the amount of duplicated data stored in memory.
- Share common, immutable data between multiple objects.
- Separate shared state from object-specific state.
- Improve resource usage when many similar objects are required.

## Problem: Duplicated Object State

Applications may create thousands or millions of similar objects. If every object stores the same data independently, memory is wasted.

For example, a text editor, game, or graphics application may create many objects that share the same:

- Font or style information.
- Texture or image data.
- Character type.
- Configuration values.
- Metadata.

The following diagram represents the **before** situation, where similar objects store duplicate copies of common data:

![Before applying the Flyweight pattern](before_flyweight.png)

In this design, every object carries its own copy of shared data. As the number of objects grows, memory consumption also increases.

## Solution: Share Common Data

The Flyweight pattern extracts common data into shared Flyweight objects. Individual objects keep only their unique state and reference or reuse the shared data.

The **after** diagram represents the optimized design:

![After applying the Flyweight pattern](after_flyweight.png)

Multiple objects now share the same Flyweight instance instead of storing duplicate copies. This reduces memory usage while preserving the behavior of each object.

## Intrinsic and Extrinsic State

The Flyweight pattern divides object state into two categories.

### Intrinsic State

Intrinsic state is shared by multiple objects and does not change based on the object using it.

Examples include:

- Font information.
- Character type.
- Texture data.
- Shared configuration.
- Common formatting rules.

Intrinsic state is stored inside the Flyweight object and should generally be immutable.

### Extrinsic State

Extrinsic state is specific to each object or usage. It is supplied by the client when the Flyweight performs an operation.

Examples include:

- Position.
- Coordinates.
- Object identifier.
- Current document or user context.
- Runtime-specific values.

Extrinsic state is not stored in the shared Flyweight. Keeping it outside the Flyweight makes safe sharing possible.

## Components

### 1. Flyweight

Defines the interface through which shared objects receive and use extrinsic state.

### 2. Concrete Flyweight

Stores intrinsic state and implements the Flyweight interface.

### 3. Flyweight Factory

Creates, stores, and reuses Flyweight objects. It returns an existing Flyweight when one with the requested intrinsic state already exists.

### 4. Client

Maintains extrinsic state and uses the Flyweight Factory to obtain shared objects.

## Example: Text Editor

A text editor can use Flyweights for repeated character formatting:

- The Flyweight stores the character and font details.
- The client stores the character position in the document.
- Multiple document positions reuse the same Flyweight when their intrinsic state is identical.

```text
Document Character
        |
        v
Flyweight Factory
        |
        v
Shared Character Style
        |
        +--> Extrinsic state: position, line, column
```

## Typical Flow

1. The client requests a Flyweight using intrinsic-state values.
2. The factory checks whether an equivalent Flyweight already exists.
3. The factory returns the existing object or creates and caches a new one.
4. The client supplies extrinsic state when using the Flyweight.
5. The Flyweight performs the operation using shared and supplied state.

## Before and After Comparison

| Aspect | Before Flyweight | After Flyweight |
|---|---|---|
| Common data | Duplicated in every object | Stored once in a shared Flyweight |
| Object-specific data | Stored in each object | Kept as extrinsic state by the client |
| Memory usage | Increases significantly with object count | Reduced through sharing |
| Creation | Every object stores all state | Factory reuses equivalent Flyweights |
| Best suited for | Small or unique object sets | Large collections of similar objects |

## Benefits

- Reduces memory consumption.
- Avoids duplicate storage of shared data.
- Improves resource usage when many similar objects are created.
- Centralizes creation and reuse of shared objects.
- Makes shared immutable data explicit.
- Can improve application scalability for large object collections.

## Trade-offs

- Adds complexity to the object model.
- Requires careful separation of intrinsic and extrinsic state.
- Passing extrinsic state can make method calls more complicated.
- Shared objects should generally be immutable or safely managed.
- The pattern may not improve performance when objects are few or mostly unique.
- Cached Flyweights may remain in memory for a long time if the cache is not managed.

## When to Use

Use the Flyweight pattern when:

- A very large number of similar objects must be created.
- Objects share substantial amounts of common data.
- Memory usage is a significant concern.
- The shared state can be separated from object-specific state.
- Flyweight objects can be safely shared between clients.

## When to Avoid

Avoid the Flyweight pattern when:

- The number of objects is small.
- Objects contain mostly unique state.
- Sharing would make the code harder to understand without meaningful resource savings.
- The shared state is frequently mutable or not thread-safe.

## Flyweight and Caching

A Flyweight Factory commonly uses a cache or map keyed by intrinsic state. The cache ensures that only one shared object is created for each unique combination of intrinsic values.

The cache should be managed carefully. Depending on the application, it may require bounded storage, eviction, weak references, or explicit cleanup.

## Summary

The Flyweight pattern reduces memory usage by sharing common intrinsic state and passing object-specific extrinsic state only when needed.

The `before_flyweight.png` diagram illustrates duplicated state, while `after_flyweight.png` illustrates how shared Flyweight objects remove that duplication. The pattern is most effective for large collections of similar, relatively immutable objects.


## As per the exmaple below is the class diagram
![Class Diagram of the Example Implemented with Flyweight](flyweight.svg)