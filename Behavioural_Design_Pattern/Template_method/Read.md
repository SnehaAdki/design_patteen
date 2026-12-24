# Template Method Design Pattern

The **Template Method** is a behavioral design pattern that defines the skeleton of an algorithm in a base class while allowing subclasses to customize selected steps without changing the overall algorithm structure.

It breaks a known problem into ordered steps, places those steps in a single template method, and allows subclasses to provide their own implementations for variable steps.

## Intent

- Define a standard algorithm structure in a base class.
- Keep the order of algorithm steps consistent.
- Allow subclasses to customize selected steps.
- Reuse common algorithm logic.
- Prevent subclasses from changing the overall workflow.

## Problem

Several classes may perform the same general process, but some individual steps differ between implementations.

For example, different data processors may follow the same workflow:

1. Read data.
2. Parse data.
3. Validate data.
4. Process data.
5. Generate output.

If each subclass implements the entire workflow independently, the algorithm is duplicated and the order of steps may become inconsistent.

## Solution

The Template Method pattern moves the common workflow into a base class. The base class provides a template method that calls a series of operations in a fixed order.

Subclasses override only the steps that vary. Common steps remain implemented once in the base class.

## Template Method Structure

```python
class DataProcessor:
    def process(self):
        self.read_data()
        self.parse_data()
        self.validate_data()
        self.process_data()
        self.generate_output()

    def read_data(self):
        raise NotImplementedError

    def parse_data(self):
        raise NotImplementedError

    def validate_data(self):
        pass

    def process_data(self):
        raise NotImplementedError

    def generate_output(self):
        raise NotImplementedError
```

The `process()` method is the **Template Method**. It defines the algorithm skeleton and controls the order of execution.

## Components

### 1. Abstract Class

Defines the Template Method and the primitive operations used by the algorithm.

### 2. Template Method

Defines the fixed sequence of algorithm steps. It should generally not be overridden by subclasses.

### 3. Abstract or Required Operations

Steps that subclasses must implement because their behavior differs between implementations.

### 4. Concrete Operations

Common steps implemented once in the base class and reused by all subclasses.

### 5. Hooks

Optional methods that subclasses may override to modify or extend the algorithm. A hook may have a default implementation in the base class.

### 6. Concrete Subclasses

Implement the variable steps while following the workflow defined by the Template Method.

## Typical Flow

1. The Client creates a Concrete Subclass.
2. The Client calls the Template Method.
3. The Template Method executes the algorithm steps in a fixed order.
4. Required operations are delegated to the subclass.
5. Optional hooks are invoked when appropriate.
6. The complete algorithm finishes without the subclass controlling the workflow.

```text
Client
  |
  v
Concrete Subclass
  |
  v
Template Method
  |
  +--> Step 1
  +--> Step 2: subclass implementation
  +--> Step 3: shared implementation
  +--> Step 4: optional hook
```

## Example: Report Generation

A report-generation framework may use the same process for different report formats:

```text
Generate Report
├── Fetch data
├── Format data
├── Add header
├── Add body
└── Export report
```

A `PdfReport` and a `CsvReport` can share the workflow while implementing format-specific steps differently.

## Benefits

- Reuses common algorithm logic.
- Prevents duplication of workflow code.
- Guarantees a consistent step order.
- Allows subclasses to customize selected operations.
- Centralizes changes to the common algorithm.
- Makes the overall process easier to understand.
- Supports the Hollywood Principle: “Do not call us; we will call you.”

## Trade-offs

- Uses inheritance, which creates coupling between the base class and subclasses.
- Subclasses may be restricted by the algorithm structure defined in the base class.
- A large base class can become difficult to maintain.
- Changes to the Template Method may affect every subclass.
- Incorrectly exposed hooks may allow subclasses to break required invariants.

## Template Method vs Strategy

- **Template Method:** Uses inheritance. The base class defines the algorithm structure and subclasses customize steps.
- **Strategy:** Uses composition. The Context delegates the complete algorithm to a replaceable strategy object.
- Template Method is useful when the workflow is fixed but individual steps vary.
- Strategy is useful when complete algorithms need to be selected or replaced at runtime.

## When to Use

Use the Template Method pattern when:

- Several implementations follow the same algorithm structure.
- The order of operations must remain consistent.
- Only a few steps vary between implementations.
- Common workflow logic should be reused.
- Subclasses should customize behavior without controlling the full process.

## When to Avoid

Avoid the Template Method pattern when:

- Algorithms differ significantly in structure.
- Runtime algorithm replacement is required.
- Inheritance would create excessive coupling.
- Composition through the Strategy pattern provides a simpler design.

## Summary

The Template Method pattern defines an algorithm skeleton in a base class and delegates selected steps to subclasses. It standardizes the overall workflow while preserving flexibility for implementation-specific behavior.


## Tempale Method Design Pattern CLass diagram w.r.t the implementation
![Tempale Method Design Pattern CLass diagram w.r.t the implementation](template_method.svg)