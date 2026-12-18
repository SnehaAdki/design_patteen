# Prototype Design Pattern

The **Prototype** is a creational design pattern used when an application needs to create new objects by copying existing objects instead of constructing them from scratch.

This pattern is especially useful when the object is complex, expensive to create, or requires significant configuration.

## Purpose

The Prototype pattern allows you to:

- Create a new object by copying an existing object.
- Avoid repeating complex initialization logic.
- Copy an object without depending on its concrete class.
- Keep the copying logic inside the object being copied.
- Work with objects through a common interface.

## Problem

Creating a complex object from scratch can be difficult because:

- The object may require many initialization steps.
- Some fields or internal details may not be directly accessible.
- The client may know only the object's interface, not its concrete class.
- Copying fields individually creates tight coupling to the object's internal structure.
- Changes to the original class may require changes to the copying code.

## Solution

The Prototype pattern moves the copying responsibility into the object itself.

The client requests a copy through a common interface without needing to know:

- The concrete class of the object.
- How the object is initialized.
- Which fields must be copied.
- How the internal state is duplicated.

## Key Characteristics

- An existing object acts as a prototype.
- The prototype provides a method for creating its copy.
- The client depends on an interface rather than a concrete class.
- Object creation is replaced with object duplication.
- The pattern reduces coupling between the client and the object's internal structure.

## Typical Flow

1. The client receives or creates a prototype object.
2. The client requests a copy through the prototype interface.
3. The prototype creates and returns a new object.
4. The client uses the copied object independently of the original.

## Common Use Cases

The Prototype pattern can be useful for:

- Creating complex objects with repeated configurations.
- Generating preconfigured test objects.
- Creating sample objects for testing.
- Supporting pre-production environments.
- Duplicating objects when construction is expensive.
- Creating variations of an existing object.

## Benefits

- Avoids complex object construction.
- Reduces duplication of initialization logic.
- Hides the concrete class from the client.
- Reduces coupling to the object's internal structure.
- Makes it easier to create preconfigured object variations.
- Keeps copy behavior close to the object being copied.

## Considerations

The copying strategy must be selected carefully:

- A **shallow copy** duplicates the object but may share references to nested objects.
- A **deep copy** duplicates the object and its nested objects.
- The appropriate strategy depends on whether the copied object should share or own its nested state.



## As per the exmaple below is the class diagram
![Class Diagram of the Example Implemented](Prototype.svg)