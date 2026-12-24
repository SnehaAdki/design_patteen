# Interpreter Design Pattern

The **Interpreter** is a behavioral design pattern that defines a representation for a language or grammar and provides an interpreter for evaluating expressions written in that language.

It is useful when an application needs to process a simple, well-defined language, rule set, query, or expression.

## Intent

- Represent grammar rules as classes.
- Interpret and evaluate expressions recursively.
- Separate the grammar structure from the evaluation logic.
- Make it possible to add or modify language rules through new expression classes.
- Process domain-specific languages and rule-based expressions.

## Problem

An application may need to evaluate expressions or commands written in a small language. Examples include:

- Mathematical expressions.
- Boolean rules.
- Search filters.
- Permission expressions.
- Configuration rules.
- Query languages.
- Pattern matching expressions.

Implementing all grammar rules in one large conditional block makes the parser difficult to maintain and extend. Each new rule can increase the complexity of the existing logic.

## Solution

The Interpreter pattern models each grammar rule as an expression object. The expression objects form a tree and recursively evaluate themselves against a shared Context.

The client builds or receives an expression tree and asks the root expression to interpret the input.

![Interpreter example](example.png)

## Grammar and Expression Tree

A grammar defines the valid structure of the language. For example, a simple arithmetic grammar could be represented as:

```text
Expression ::= Number | Expression + Expression | Expression - Expression
```

The input is converted into an expression tree:

```text
        AdditionExpression
             /       \
     Number(2)     Number(3)
```

Evaluating the root expression recursively produces the result `5`.

## Components

### 1. Abstract Expression

Defines the common `interpret(context)` operation for all expression types.

### 2. Terminal Expression

Represents a basic element of the grammar that does not contain another expression.

Examples include:

- Numbers.
- Variables.
- Boolean values.
- Words or tokens.

### 3. Non-terminal Expression

Represents a grammar rule composed of one or more expressions. It usually evaluates its child expressions recursively.

Examples include:

- Addition expressions.
- Subtraction expressions.
- Logical AND expressions.
- Logical OR expressions.
- Comparison expressions.

### 4. Context

Stores the input and any information required during interpretation, such as variable values, configuration, or runtime state.

### 5. Client

Builds the expression tree and invokes interpretation on the root expression.

## Typical Flow

1. The client receives or defines an input expression.
2. The input is parsed into an expression tree.
3. Terminal and non-terminal expression objects are created.
4. The client creates a Context containing the required values.
5. The client calls `interpret(context)` on the root expression.
6. Each non-terminal expression recursively interprets its child expressions.
7. The final result is returned to the client.

```text
Client
  |
  v
Expression Tree
  |
  +--> Terminal Expression
  |
  +--> Non-terminal Expression
          |
          v
       Context
```

## Example: Boolean Rules

A permission rule such as:

```text
admin AND (editor OR owner)
```

can be represented by an expression tree:

```text
             AND
            /   \
         admin   OR
                /  \
            editor owner
```

Each terminal expression checks a value in the Context, while the non-terminal expressions combine the results.

## Terminal and Non-terminal Expressions

| Expression type | Responsibility | Example |
|---|---|---|
| Terminal Expression | Evaluates a basic value without child expressions | `Number`, `Variable`, `Admin` |
| Non-terminal Expression | Combines and evaluates child expressions | `Add`, `And`, `Or`, `Compare` |

## Benefits

- Provides a clear object-oriented representation of grammar rules.
- Supports recursive evaluation of expression trees.
- Makes individual grammar rules easier to understand and test.
- Allows new expressions to be added without rewriting every existing expression.
- Works well for small domain-specific languages.
- Separates expression structure from the Context used during evaluation.

## Trade-offs

- Large grammars can create many classes and become difficult to maintain.
- Expression trees may use significant memory for complex inputs.
- Interpretation can be slower than compiled or optimized parsing approaches.
- Error reporting and syntax validation require additional design.
- For complex languages, a dedicated parser generator may be more appropriate.

## When to Use

Use the Interpreter pattern when:

- The grammar is simple and well-defined.
- Expressions need to be evaluated repeatedly.
- Rules can naturally be represented as a tree.
- New grammar rules may be added over time.
- A small domain-specific language is required.
- Readability and extensibility are more important than maximum parsing performance.

## When to Avoid

Avoid the Interpreter pattern when:

- The grammar is large or highly complex.
- The language requires advanced parsing or optimization.
- Performance is critical for very large inputs.
- A mature parser library or parser generator already solves the problem.

## Summary

The Interpreter pattern represents grammar rules as expression objects and evaluates them recursively. Terminal expressions represent basic values, while non-terminal expressions combine other expressions. The `example.png` diagram illustrates how the expression structure supports interpretation.


![interpreter_implementation](interpreter_implementation.svg)