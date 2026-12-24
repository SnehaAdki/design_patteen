# Command Design Pattern

The **Command** is a behavioral design pattern that encapsulates a request as an object. This allows a request to be parameterized, stored, queued, logged, retried, or undone independently of the object that performs the operation.

## Intent

- Encapsulate a request as an object.
- Reduce coupling between the user interface and business logic.
- Separate the object that issues a request from the object that executes it.
- Support queuing, logging, scheduling, retrying, and undoing operations.
- Treat actions as data that can be stored or passed around.

## Problem

In a tightly coupled design, a graphical user interface directly calls business logic or receiver methods. The UI must know:

- Which business object to create.
- Which method to call.
- Which parameters are required.
- How the operation should be executed.
- How undo, logging, or retry behavior should be handled.

This makes the UI difficult to change and ties it directly to the business layer.

The following diagram represents the **before** design, where the user interface communicates directly with business logic:

![Before applying the Command pattern](before_command.png)

## Solution

The Command pattern introduces a Command object between the request sender and the business logic.

The graphical interface creates or receives a command and asks an Invoker to execute it. The command stores the required information and delegates the actual work to a Receiver.

The following diagram represents the **after** design, where the UI is decoupled from the business logic through Command objects:

![After applying the Command pattern](after_command.png)

## Components

### 1. Command

Defines the common interface for executing an operation, commonly through an `execute()` method. It may also define an `undo()` method.

### 2. Concrete Command

Stores a reference to a Receiver and translates the command request into one or more receiver operations.

### 3. Receiver

Contains the actual business logic required to perform the operation.

### 4. Invoker

Stores and triggers commands. It does not need to know how the operation is performed.

Examples include:

- Buttons.
- Menus.
- Job schedulers.
- Queues.
- Transaction managers.

### 5. Client

Creates the Concrete Command, configures it with the appropriate Receiver, and passes it to the Invoker.

## Typical Flow

1. The Client creates a Receiver.
2. The Client creates a Concrete Command and passes the Receiver to it.
3. The Client assigns the Command to an Invoker.
4. The Invoker calls `execute()` on the Command.
5. The Command delegates the operation to the Receiver.
6. The Receiver performs the business operation.

```text
Client
  |
  v
Concrete Command
  |
  v
Invoker ---- executes ----> Command
                              |
                              v
                           Receiver
```

## Example

Consider a text editor with a toolbar button for saving a document:

- `SaveCommand` represents the save action.
- `Editor` is the Receiver that contains the save logic.
- `ToolbarButton` is the Invoker.
- The UI only triggers the command and does not directly call the editor's internal methods.

The same command can be executed by a button, keyboard shortcut, scheduled task, or command queue.

## Benefits

- Reduces coupling between the UI and business logic.
- Separates request creation from request execution.
- Allows commands to be queued or scheduled.
- Supports undo and redo operations.
- Supports logging and audit trails.
- Makes retrying failed operations easier.
- Allows the same command to be triggered by different invokers.
- Improves testability by allowing commands and receivers to be tested independently.

## Trade-offs

- Adds extra classes for commands and receivers.
- Simple operations may become unnecessarily complex.
- Managing command history can require additional memory.
- Undo behavior may be difficult for operations with external side effects.
- A large command system requires clear naming and organization.

## Common Use Cases

- GUI buttons and menu actions.
- Undo and redo functionality.
- Task queues and background jobs.
- Transaction processing.
- Macro recording.
- Scheduled operations.
- Remote operation requests.
- Audit logging and replayable workflows.

## Command and Dependency Management

The Command pattern reduces direct dependencies by ensuring that the sender depends on a command interface rather than a concrete business operation. The command depends on the Receiver, while the Invoker only knows how to execute commands.

This separation allows the presentation layer and business layer to evolve independently.

## Summary

The Command pattern converts a request into an object. The `before_command.png` diagram shows direct communication between the UI and business logic, while the `after_command.png` diagram shows how commands decouple the sender from the receiver and enable features such as queuing, logging, undo, and scheduling.



![Implementation of the example with command DP](command.svg)
