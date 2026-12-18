# Abstract Factory Design Pattern

The **Abstract Factory** is a creational design pattern that provides an interface for creating families of related or dependent objects without specifying their concrete classes.

It is one level of abstraction above the Factory Method pattern. Instead of creating a single product, an Abstract Factory creates multiple related products that are designed to work together.

## Intent

The Abstract Factory pattern:

- Encapsulates the creation of related objects.
- Provides a common interface for creating product families.
- Hides concrete implementations from the client.
- Ensures that related products are created consistently.
- Separates object creation from object usage.

## Example

Consider an application that supports multiple data sources.

A data source may include:

- A database connection.
- A user input handler.
- A query executor.
- A transaction manager.

Each database type can have its own family of related implementations. For example:

- MySQL connection and MySQL query executor.
- PostgreSQL connection and PostgreSQL query executor.
- Oracle connection and Oracle query executor.

The client communicates with the abstract interfaces and does not need to know which concrete database implementation is being used.

![Abstract Factory overview](image.png)

## When to Use the Abstract Factory

### 1. Related Product Families

Use the pattern when the application must create multiple related objects that are intended to work together.

### 2. Switching Product Families

Use it when the complete family of implementations may change based on configuration or runtime requirements.

For example, the application can switch from a MySQL product family to a PostgreSQL product family without changing the client code.

### 3. Hiding Concrete Implementations

The client depends only on abstract interfaces. The concrete classes and their creation logic remain hidden inside the factory implementations.

### 4. Maintaining Compatibility

The pattern helps ensure that products created by the same factory are compatible with one another.

## Components

### 1. Abstract Products

Interfaces or abstract classes that define the common behavior of each product type.

Examples:

- `DatabaseConnection`
- `QueryExecutor`
- `TransactionManager`

### 2. Concrete Products

Implementations of the abstract products for a particular product family.

Examples:

- `MySQLConnection`
- `MySQLQueryExecutor`
- `PostgreSQLConnection`
- `PostgreSQLQueryExecutor`

### 3. Abstract Factory

Defines methods for creating each type of abstract product.

### 4. Concrete Factories

Implement the abstract factory and create products belonging to a specific family.

Examples:

- `MySQLFactory`
- `PostgreSQLFactory`

### 5. Client

Uses the abstract factory and abstract products without depending on concrete classes.

## General Flow

1. The client selects or receives a concrete factory.
2. The client requests related products through the abstract factory.
3. The concrete factory creates products from the same product family.
4. The client uses the products through their abstract interfaces.
5. The client remains independent of concrete implementations.

## Benefits

- Encapsulates the creation of related objects.
- Reduces coupling between the client and concrete classes.
- Ensures compatibility between products in the same family.
- Makes it easier to switch between product families.
- Supports separation of concerns.
- Improves testability by allowing alternative factory implementations.

## Trade-offs

- Adds additional interfaces and classes.
- Can increase the overall complexity of the application.
- Adding a new product type may require changes to every factory implementation.
- May be excessive when only one product type needs to be created.

## Abstract Factory vs Factory Method

- **Factory Method** creates one type of product through inheritance or a factory method.
- **Abstract Factory** creates families of related products through a group of factory methods.
- Abstract Factory commonly uses Factory Methods internally to create individual products.


## As per the exmaple below is the class diagram
![Class Diagram of the Example Implemented](class_diagram.svg)