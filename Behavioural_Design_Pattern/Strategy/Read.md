# Strategy Design Pattern

The **Strategy** is a behavioral design pattern that defines a family of interchangeable algorithms, encapsulates each algorithm in a separate class, and allows the algorithm to be selected or changed at runtime.

The client uses a Context object instead of depending directly on a particular algorithm.

## Intent

- Encapsulate interchangeable algorithms behind a common interface.
- Change an algorithm at runtime without modifying the Context.
- Replace large conditional blocks with separate strategy classes.
- Keep algorithm implementations independent from the object that uses them.
- Add new algorithms without changing existing strategy clients.

## Problem

A class may need to perform the same general operation in different ways. A common implementation is a large conditional structure:

```python
if payment_type == "card":
    process_card_payment()
elif payment_type == "upi":
    process_upi_payment()
elif payment_type == "cash":
    process_cash_payment()
```

As more algorithms are added, the class becomes difficult to maintain and test. The class contains too many responsibilities and must change whenever a new algorithm is introduced.

## Solution

The Strategy pattern extracts each algorithm into a separate Concrete Strategy class. All strategies implement a common Strategy interface.

A Context stores a reference to the selected Strategy and delegates the operation to it. The Strategy can be selected during construction or changed later at runtime.

![Strategy example](consider_example.png)

The example illustrates how a Context can work with different algorithm objects through a common interface without containing the implementation details of each algorithm.

## Components

### 1. Strategy

Defines the common interface for all supported algorithms.

### 2. Concrete Strategies

Implement different versions of the algorithm defined by the Strategy interface.

Examples include:

- `CardPaymentStrategy`
- `UpiPaymentStrategy`
- `CashPaymentStrategy`

### 3. Context

Stores a reference to a Strategy and delegates the required operation to it. The Context may allow the Strategy to be replaced at runtime.

### 4. Client

Selects or creates the appropriate Strategy and supplies it to the Context.

## Typical Flow

1. The Client creates one or more Concrete Strategies.
2. The Client selects a Strategy.
3. The Client provides the Strategy to the Context.
4. The Context calls the common Strategy operation.
5. The selected Strategy executes its algorithm.
6. The Client can replace the Strategy when requirements change.

```text
Client
  |
  v
Context ---- uses ----> Strategy
                          ^
             +------------+------------+
             |                         |
   Concrete Strategy A       Concrete Strategy B
```

## Example: Sorting Algorithms

A `Sorter` can act as the Context while different sorting algorithms act as Strategies:

- `QuickSortStrategy`
- `MergeSortStrategy`
- `HeapSortStrategy`

The `Sorter` does not need to know how each algorithm works. It only calls the common operation:

```python
sorter.set_strategy(MergeSortStrategy())
sorter.sort(data)

sorter.set_strategy(QuickSortStrategy())
sorter.sort(data)
```

The algorithm can change without changing the `Sorter` implementation.

## Runtime Strategy Selection

Strategies can be selected based on:

- User preferences.
- Configuration.
- Input size.
- Performance requirements.
- Environment or platform.
- Security or compliance rules.
- Runtime business conditions.

## Benefits

- Removes algorithm-specific conditional logic from the Context.
- Supports runtime algorithm selection.
- Makes individual algorithms easier to test.
- Allows new algorithms to be added with minimal changes.
- Promotes composition over inheritance.
- Keeps each algorithm focused on one responsibility.
- Supports the Open/Closed Principle.

## Trade-offs

- Adds additional interfaces and classes.
- The Client must understand the available strategies and choose appropriately.
- Passing data to strategies may require a consistent interface.
- Using a strategy can be excessive for a simple algorithm with no variation.
- Different strategies may require different configuration or input data.

## Strategy vs State

- **Strategy:** The Client usually chooses the algorithm, and the strategy normally does not control the Context's lifecycle.
- **State:** The Context changes behavior based on its internal state, and state objects may trigger transitions.
- Strategy represents a replaceable algorithm; State represents a condition or lifecycle stage.

## Strategy vs Template Method

- **Strategy:** Uses composition to select an algorithm at runtime.
- **Template Method:** Uses inheritance to define an algorithm skeleton and allows subclasses to override selected steps.

## When to Use

Use the Strategy pattern when:

- Several algorithms solve the same problem in different ways.
- The algorithm should be selected or changed at runtime.
- A class contains complex conditional algorithm logic.
- New algorithms may be added over time.
- Algorithms need to be tested independently.
- The Context should remain independent of concrete algorithm implementations.

## When to Avoid

Avoid the Strategy pattern when:

- There is only one stable algorithm.
- The conditional logic is small and unlikely to change.
- Adding strategy classes would add more complexity than value.
- Clients cannot reasonably choose between the available strategies.

## Summary

The Strategy pattern encapsulates interchangeable algorithms behind a common interface. A Context delegates work to the selected Strategy, allowing behavior to change at runtime without modifying the Context. The `consider_example.png` image demonstrates how different algorithm implementations can be used through the same Context.


![Strategy example as per the implementation](strategy_implementation.svg)