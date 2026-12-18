# Singleton Design Pattern

The **Singleton** is a creational design pattern that ensures a class has only one instance throughout the application and provides a global point of access to that instance.

## Intent

- Restrict the instantiation of a class to a single object.
- Provide a controlled and globally accessible point of access.
- Ensure that the same instance is reused wherever it is required.

## Common Use Cases

Singleton can be useful when exactly one shared instance is required, such as:

1. Network manager
2. Database connection manager
3. Application-wide logger
4. Configuration manager
5. Shared cache
6. Utility services with shared state

## Key Characteristics

- The class controls its own instance creation.
- The constructor is typically private or otherwise restricted.
- A static method or property provides access to the single instance.
- The instance is created either eagerly or lazily.
- The implementation must consider thread safety when used in a concurrent application.

## Advantages

1. **Single instance**

   Ensures that only one instance of the class exists.

2. **Controlled access**

   Provides a centralized access point to the shared resource.

3. **Resource management**

   Can prevent unnecessary creation of expensive resources, such as database connections or configuration objects.

4. **Consistent state**

   All consumers access the same instance and therefore share the same state.

## Disadvantages

1. **Can violate the Single Responsibility Principle**

   A Singleton may be responsible for both managing its business functionality and controlling its own lifecycle.

2. **Reduced testability**

   Global access makes it difficult to replace the Singleton with a mock, stub, or test-specific implementation.

3. **Tight coupling**

   Components that directly access the Singleton become tightly coupled to its concrete implementation.

4. **Hidden dependencies**

   A class may appear to have no dependencies in its constructor while still relying on a global Singleton internally.

5. **Shared mutable state**

   Changes made by one component can affect other components unexpectedly.

6. **Lifecycle management concerns**

   The Singleton's lifetime is often tied to the application lifetime, which can make initialization, cleanup, and resource release more difficult.

7. **Concurrency risks**

   Incorrect lazy initialization can create multiple instances when accessed concurrently unless the implementation is thread-safe.

## When to Use Singleton

Use Singleton only when:

- The application genuinely requires exactly one instance.
- The shared resource has a clearly defined lifecycle.
- Global access is necessary and intentional.
- The implementation can be tested and replaced when required.

## When to Avoid Singleton

Avoid Singleton when:

- The class does not need to have a single instance.
- Dependency injection can provide a cleaner solution.
- The object contains frequently changing shared state.
- Global access would create tight coupling between components.
- Multiple independent instances may be required in the future.

## Recommended Alternative

Prefer **dependency injection** when possible. A dependency injection container can manage a service with singleton lifetime while keeping dependencies explicit and improving testability.

## Note : 
   Works in a single threaded applicaiton not in a multi threaded application

## As per the exmaple below is the class diagram
![Class Diagram of the Example Implemented w.r.t to the single thread](class_diagram_singethread.svg)

![Class Diagram of the Example Implemented w.r.t to the multi thread](class_diagram_multithread.svg)