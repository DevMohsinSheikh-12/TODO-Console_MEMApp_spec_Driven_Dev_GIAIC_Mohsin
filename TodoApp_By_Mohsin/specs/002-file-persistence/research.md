# Research: File Persistence Implementation for Todo Evolution

## Overview
This document captures research findings for implementing file-based persistence in the Todo Evolution application. The goal is to make tasks persistent across application restarts by storing them in a JSON file (`todo_data.json`) in the project root directory.

## Research Tasks and Findings

### 1. JSON Serialization of Complex Objects with Datetime Fields

**Task**: Research best practices for serializing Python objects with datetime fields to JSON format.

**Decision**: Use a custom serialization approach with `default=str` parameter in `json.dump()` to handle datetime objects.

**Rationale**: The `default=str` parameter allows datetime objects to be automatically converted to ISO format strings. For more complex control, we can implement a custom encoder function.

**Alternatives considered**:
- Using `jsonpickle` library: Would violate the "standard library only" constraint
- Manual conversion before serialization: More verbose but gives complete control
- Custom JSONEncoder subclass: Clean approach but slightly more complex

### 2. Safe File Operations to Prevent Data Loss

**Task**: Research best practices for safely writing to files to prevent data corruption or loss.

**Decision**: Implement atomic file writes by writing to a temporary file first and then renaming it.

**Rationale**: Writing to a temporary file and then renaming it is an atomic operation on most systems, preventing data corruption if the application crashes during the write operation.

**Alternatives considered**:
- Direct file overwrite: Simple but risky if the application crashes during write
- File locking mechanisms: More complex and not necessary for single-user application

### 3. Proper Handling of File Permissions and Disk Space Issues

**Task**: Research how to handle file permission errors and disk space issues gracefully.

**Decision**: Implement comprehensive exception handling around file operations and provide user-friendly error messages.

**Rationale**: Catching specific exceptions like `PermissionError` and `OSError` (for disk space) allows the application to continue operating while informing the user of the issue.

**Alternatives considered**:
- Ignoring file errors: Would lead to silent failures
- Crashing the application: Would provide poor user experience

### 4. Efficient Loading Large Numbers of Tasks

**Task**: Research approaches for efficiently loading potentially large numbers of tasks from the JSON file.

**Decision**: Load all tasks at startup since the application is designed for personal use with a reasonable number of tasks.

**Rationale**: For a personal todo application, the number of tasks is expected to be manageable (hundreds, not thousands). Loading all tasks at startup provides the simplest implementation and ensures consistency.

**Alternatives considered**:
- Lazy loading: Would complicate the implementation
- Pagination: Unnecessary for personal use case

### 5. Signal Handling for Graceful Shutdown

**Task**: Research best practices for handling system signals (like SIGINT for Ctrl+C) to ensure data is saved on exit.

**Decision**: Use both `atexit` module and signal handling to ensure data is saved on various exit scenarios.

**Rationale**: The `atexit` module registers functions to be called when the interpreter exits normally. Additionally, handling SIGINT with `signal.signal()` ensures data is saved when the user presses Ctrl+C.

**Alternatives considered**:
- Only using atexit: Would miss signal-based exits
- Only using signal handlers: Would miss normal exits

## Key Findings Summary

1. **Datetime Serialization**: Use `obj.isoformat()` for datetime objects when preparing data for JSON serialization
2. **Safe File Writes**: Write to a temporary file first, then rename to the target file
3. **Error Handling**: Catch specific exceptions and provide user-friendly messages without exposing stack traces
4. **Shutdown Handling**: Combine `atexit` and signal handlers for comprehensive coverage
5. **Performance**: For personal use, loading all tasks at startup is acceptable

## Implementation Recommendations

Based on the research, the following implementation approach is recommended:

1. Create a `PersistentTodoStore` class that extends the current functionality
2. Implement `load_from_file()` with proper error handling for missing/corrupted files
3. Implement `save_to_file()` with atomic writes and comprehensive error handling
4. Use `atexit.register()` to ensure data is saved on normal exit
5. Use `signal.signal()` to handle SIGINT (Ctrl+C) for graceful shutdown
6. Ensure all datetime objects are properly serialized to ISO format and deserialized back to datetime objects