# Proxy Design Pattern

The **Proxy** is a structural design pattern that provides a substitute or representative object in front of another object called the **Real Subject**.

The Proxy implements the same interface as the Real Subject, allowing the client to use the Proxy without knowing whether it is interacting with the real object or its representative.

## Intent

- Control access to an underlying object.
- Manage the lifecycle of an expensive or remote object.
- Delay object creation until it is needed.
- Add access control, caching, logging, validation, or monitoring.
- Reduce the client's direct dependency on the real subject.

## Problem

A client may need to use an object that is expensive to create, remote, sensitive, or difficult to access directly.

Direct access can lead to problems such as:

- Creating an expensive object before it is needed.
- Allowing unauthorized access.
- Repeating expensive operations.
- Coupling the client to lifecycle or communication details.
- Making remote or resource-intensive operations difficult to manage.

The following diagram represents the **before** design, where the client accesses the real object directly:

![Before applying the Proxy pattern](before_proxy.png)

## Solution

The Proxy is placed between the client and the Real Subject. It exposes the same interface and controls how requests reach the underlying object.

The Proxy can perform additional work before or after delegating a request, or it can decide whether the request should be forwarded at all.

The following diagram represents the **after** design, where the client communicates through the Proxy:

![After applying the Proxy pattern](after_proxy.png)

## Components

### 1. Subject

Defines the common interface shared by the Proxy and the Real Subject.

### 2. Real Subject

Provides the actual business functionality required by the client.

### 3. Proxy

Implements the Subject interface and maintains a reference to the Real Subject. It controls access and may add supporting behavior.

### 4. Client

Uses the Subject interface and does not need to know whether the request is handled by the Proxy or the Real Subject.

## Common Proxy Types

### 1. Virtual Proxy

Delays the creation of an expensive object until it is actually required.

### 2. Protection Proxy

Controls access based on permissions, roles, or authentication.

### 3. Remote Proxy

Represents an object located in another process, machine, or service and handles communication details.

### 4. Caching Proxy

Stores the results of expensive operations and returns cached results when possible.

### 5. Logging or Monitoring Proxy

Records requests, timing, errors, or usage metrics without changing the Real Subject.

## Example

A `ReportProxy` may represent a report service that takes a long time to initialize or retrieve data.

The proxy can:

- Delay report creation until `generate_report()` is called.
- Check whether the user has permission to view the report.
- Return a cached report when the same request was recently made.
- Log the request and execution time.
- Delegate the final operation to the real report service.

## Typical Flow

1. The client depends on the Subject interface.
2. The client sends a request to the Proxy.
3. The Proxy performs access checks, caching, logging, or initialization as needed.
4. The Proxy forwards the request to the Real Subject when appropriate.
5. The Real Subject performs the actual operation.
6. The Proxy returns the result to the client.

## Before and After Comparison

| Aspect | Before Proxy | After Proxy |
|---|---|---|
| Client access | Directly accesses the Real Subject | Accesses the Proxy interface |
| Object creation | Often happens immediately | Can be delayed until needed |
| Access control | Implemented by the client or Real Subject | Centralized in the Proxy |
| Caching | Repeatedly handled by clients | Centralized in the Proxy |
| Remote communication | Exposed to the client | Encapsulated by the Proxy |
| Lifecycle management | Coupled to the client | Managed by the Proxy when appropriate |

## Benefits

- Controls access to the Real Subject.
- Supports lazy initialization.
- Encapsulates remote communication and resource management.
- Centralizes authorization, logging, caching, or monitoring.
- Preserves the client-facing interface.
- Allows cross-cutting behavior to be added without modifying the Real Subject.

## Trade-offs

- Adds an extra layer between the client and the Real Subject.
- Can increase response time for simple operations.
- May make debugging more difficult.
- A complex Proxy can accumulate too many responsibilities.
- Cache invalidation and lifecycle management require careful design.

## Proxy vs Decorator

- **Proxy:** Primarily controls access to an object or manages its lifecycle.
- **Decorator:** Primarily adds responsibilities or behavior to an object.
- Both patterns wrap another object and may implement the same interface.
- A single implementation can sometimes serve both purposes depending on its intent.

## When to Use

Use the Proxy pattern when:

- An object is expensive to create or access.
- Access must be controlled or authorized.
- An object is remote or communicates with an external service.
- Results can be cached.
- Requests need logging, monitoring, validation, or rate limiting.
- The object's lifecycle should be separated from the client.

## Summary

The Proxy pattern places a controlled representative in front of a Real Subject. It preserves the subject's interface while managing access, lifecycle, communication, or supporting behavior. The `before_proxy.png` diagram shows direct access, while `after_proxy.png` shows the Proxy controlling access to the underlying object.


## As per the exmaple below is the class diagram
![Class Diagram of the Example Implemented with proxy DP ](proxy.svg)