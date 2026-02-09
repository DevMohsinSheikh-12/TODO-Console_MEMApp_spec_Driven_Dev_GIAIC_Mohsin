# Feature Specification: File Persistence for Todo Evolution

**Feature Branch**: `002-file-persistence`
**Created**: 2026-02-07
**Status**: Draft
**Input**: User description: "Create the specification document for the persistence feature in Phase III of Todo Evolution. Use the latest constitution v1.3.0 as the single source of truth — especially: - Phase III now includes File Persistence as an official feature - Single file: todo_data.json in project root - Auto-load on startup - Auto-save after every change and on exit - Graceful fallback if file missing or invalid - All Phase I, Phase II, recurring tasks and reminders must remain 100% functional and unchanged Current state: - Phase I complete (add, delete, update title/desc, list, complete) - Phase II complete (due dates, priority, tags, search, filter, sort) - Recurring tasks and console-based reminders already implemented or in progress - App is currently in-memory only → this spec adds persistence on top Objective: Make tasks persistent across restarts / new terminal sessions using one JSON file. Detailed requirements: 1. File - Name: todo_data.json - Location: project root (same level as pyproject.toml) - Format: pretty-printed JSON (indent=2) - Content: array of task objects 2. Load on startup - Called automatically when InMemoryTodoStore is initialized - If file exists → parse JSON → reconstruct Task objects (convert ISO strings back to datetime) - If file missing → start with empty list, print friendly message "No saved tasks found, starting fresh" - If JSON invalid/corrupted → start empty, print "Saved data appears corrupted, starting fresh" 3. Save logic - Save after every mutating operation: add, delete, update (title/desc/due/priority/tags/recurrence), toggle complete, reschedule recurring, etc. - Save on graceful exit (quit/exit command, Ctrl+C if possible) - Use json.dump with default=str for datetime objects (save as ISO format) - Overwrite the file each time (no append or versioning needed) 4. Data serialization example (what one task should look like in JSON): { "id": 5, "title": "Weekly team sync", "description": "Discuss Q1 goals", "completed": false, "created_at": "2026-02-07T10:15:00", "due_at": "2026-02-10T14:00:00", "priority": "high", "tags": ["work", "meeting"], "recurrence": "WEEKLY", "last_completed": null, "reminder_triggered": false } 5. Storage class changes - Add to InMemoryTodoStore: - load_from_file(self) → load and populate self.tasks, update next_id if needed - save_to_file(self) → serialize self.tasks to JSON and write file - Call save_to_file after every change method - Use atexit.register to save on exit when possible 6. CLI impact - No new required commands (optional: 'save' to force save now, 'reload' to force reload) - All existing commands behave exactly the same - After restart → 'list' shows previously saved tasks 7. Error handling - No crashes on load/save failures - Log/print user-friendly messages only (no stack traces) 8. Constraints - Standard library only (json, pathlib, datetime.fromisoformat, atexit, signal if needed for Ctrl+C) - No encryption, no multi-file, no cloud sync in this phase - Do not change any Phase I / II / recurring / reminder logic Out of scope for this specification document: - Any new features beyond persistence - Changing command syntax - Adding colors, GUI, or external dependencies Output the complete specification as markdown. Use clear headings such as: - Overview - Persistence Requirements - File Format & Example - Storage Layer Changes - Load & Save Behavior - Integration with Existing Features - Error Handling - Out of Scope End with a short "Ready for Planning" note. Generate the full markdown content inside a code block."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Persistent Task Management (Priority: P1)

As a user, I want my tasks to persist across application restarts so that I don't lose my work when I close the application.

**Why this priority**: Without persistence, users lose all their tasks when they exit the application, making it unusable for real-world task management.

**Independent Test**: The application should save tasks to the `todo_data.json` file when changes are made and load them back when restarted.

**Acceptance Scenarios**:

1. **Given** I have added several tasks to the application, **When** I exit the application and restart it, **Then** all my tasks should still be available.
2. **Given** I have modified or completed tasks, **When** I restart the application, **Then** the changes should be preserved.
3. **Given** the `todo_data.json` file doesn't exist, **When** I start the application, **Then** it should start with an empty task list without crashing.

---

### User Story 2 - Graceful Error Handling (Priority: P2)

As a user, I want the application to handle corrupted or missing data files gracefully so that the application remains usable.

**Why this priority**: Users may accidentally corrupt or delete the data file, and the application should handle these situations without crashing.

**Independent Test**: The application should start normally even if the data file is missing or corrupted, with appropriate user messaging.

**Acceptance Scenarios**:

1. **Given** the `todo_data.json` file is corrupted, **When** I start the application, **Then** it should start with an empty list and show a friendly message.
2. **Given** the `todo_data.json` file has invalid JSON, **When** I start the application, **Then** it should handle the error gracefully without crashing.

---

### User Story 3 - Automatic Saving (Priority: P3)

As a user, I want my changes to be automatically saved so that I don't lose work if the application crashes.

**Why this priority**: Users expect their changes to be saved without having to manually trigger a save operation.

**Independent Test**: After performing any task modification (add, update, delete, complete), the changes should be reflected in the `todo_data.json` file.

**Acceptance Scenarios**:

1. **Given** I am using the application, **When** I add a new task, **Then** the task should be saved to the file immediately.
2. **Given** I am using the application, **When** I update a task, **Then** the changes should be saved to the file immediately.
3. **Given** I am using the application, **When** I exit using Ctrl+C, **Then** all current tasks should be saved to the file.

---

### Edge Cases

- What happens when the disk is full and the file cannot be written?
- How does the system handle concurrent access to the file (though not expected in a single-user console app)?
- What if the file permissions don't allow reading/writing?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST follow Spec-Kit Plus workflow (Specify → Plan → Tasks → Implement)
- **FR-002**: System MUST be implemented in Python 3.13+ using only standard library dependencies
- **FR-003**: System MUST use UV for package management
- **FR-004**: System MUST implement the specified Task dataclass structure with id, title, description, completed, created_at, due_at, priority, tags, recurrence, last_completed, and reminder_triggered fields
- **FR-005**: System MUST provide CLI interface with commands: add, list, update, delete, complete, help, quit
- **FR-006**: System MUST store tasks in `todo_data.json` file with auto-load on startup and auto-save on changes
- **FR-007**: System MUST use proper type annotations and Google-style docstrings
- **FR-008**: System MUST follow PEP 8 style guidelines with snake_case naming
- **FR-009**: System MUST provide user-friendly error messages without showing stack traces
- **FR-010**: System MUST implement a PersistentTodoStore with add, get_by_id, update, delete, list_all, toggle_complete, load_from_file, and save_to_file methods
- **FR-011**: System MUST comply with the current active phase requirements (Phase III)
- **FR-012**: System MUST handle file corruption gracefully by starting with empty list
- **FR-013**: System MUST support recurring tasks with patterns like DAILY, WEEKLY, MONTHLY, "EVERY X DAYS"
- **FR-014**: System MUST support time-based reminders for tasks
- **FR-015**: System MUST auto-save on graceful exit (Ctrl+C / quit command)
- **FR-016**: System MUST save to `todo_data.json` file in the project root directory
- **FR-017**: System MUST use pretty-printed JSON format with indent=2 for readability
- **FR-018**: System MUST save all Task object properties as specified in the data serialization example
- **FR-019**: System MUST load Task objects from JSON, converting ISO datetime strings back to datetime objects
- **FR-020**: System MUST update the next available ID based on the highest ID in the loaded data
- **FR-021**: System MUST save after every mutating operation (add, delete, update, toggle complete, etc.)
- **FR-022**: System MUST handle missing data file by starting with an empty task list and showing a friendly message
- **FR-023**: System MUST handle corrupted data file by starting with an empty task list and showing a friendly message
- **FR-024**: System MUST preserve all existing functionality from Phase I, II, and III while adding persistence

### Key Entities *(include if feature involves data)*

- **Task**: Represents a single todo item with all Phase III fields (id, title, description, completed, created_at, due_at, priority, tags, recurrence, last_completed, reminder_triggered)
- **PersistentTodoStore**: Handles all data operations with file persistence capabilities

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can restart the application and see their previously created tasks (100% of tasks preserved)
- **SC-002**: All existing functionality from Phases I, II, and III continues to work unchanged after persistence is added
- **SC-003**: The application handles missing or corrupted data files gracefully without crashing
- **SC-004**: Changes to tasks are automatically saved to the file without user intervention

---

## Overview

This specification outlines the implementation of file-based persistence for the Todo Evolution application. The goal is to make tasks persistent across application restarts by storing them in a JSON file (`todo_data.json`) in the project root directory. This feature will ensure that users don't lose their tasks when they exit the application, making it suitable for real-world usage.

## Persistence Requirements

The application must implement file-based persistence with the following characteristics:

- Store all tasks in a single JSON file named `todo_data.json`
- Place the file in the project root directory (same level as pyproject.toml)
- Automatically load tasks from the file when the application starts
- Automatically save tasks to the file after every change operation
- Save tasks to the file when the application exits gracefully
- Handle missing or corrupted data files gracefully

## File Format & Example

The `todo_data.json` file will contain a JSON object with a "tasks" property that holds an array of task objects. Each task object will contain all the properties of the Task dataclass serialized to JSON format.

Example of the file structure:
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Sample task",
      "description": "This is a sample task",
      "completed": false,
      "created_at": "2026-02-07T10:00:00",
      "due_at": "2026-02-10T14:00:00",
      "priority": "medium",
      "tags": ["sample", "test"],
      "recurrence": null,
      "last_completed": null,
      "reminder_triggered": false
    },
    {
      "id": 2,
      "title": "Weekly meeting",
      "description": "Team sync meeting",
      "completed": true,
      "created_at": "2026-02-06T09:00:00",
      "due_at": "2026-02-09T11:00:00",
      "priority": "high",
      "tags": ["work", "meeting"],
      "recurrence": "WEEKLY",
      "last_completed": "2026-02-09T11:00:00",
      "reminder_triggered": true
    }
  ]
}
```

## Storage Layer Changes

The InMemoryTodoStore class will be enhanced to become a PersistentTodoStore with the following new methods:

- `load_from_file(self)` - Loads tasks from the JSON file and populates the internal task storage
- `save_to_file(self)` - Serializes the internal task storage to the JSON file
- The constructor will automatically call `load_from_file()` on initialization
- All mutating methods (add, update, delete, toggle_complete, etc.) will call `save_to_file()` after making changes

## Load & Save Behavior

Loading behavior:
- When the PersistentTodoStore is initialized, it attempts to load tasks from `todo_data.json`
- If the file exists and contains valid JSON, tasks are reconstructed from the data
- If the file doesn't exist, the application starts with an empty task list
- If the file contains invalid JSON, the application starts with an empty task list
- When loading, the next available ID is updated based on the highest ID in the loaded data

Saving behavior:
- After every task modification (add, update, delete, toggle complete, etc.), the entire task list is saved to the file
- When the application exits gracefully (through quit command or Ctrl+C), the final state is saved
- The file is overwritten each time (no append or versioning)
- DateTime objects are converted to ISO format strings when saving

## Integration with Existing Features

All existing functionality from Phase I, II, and III must remain unchanged:
- Task creation, modification, deletion, and completion
- Due dates, priorities, tags, search, filter, and sort capabilities
- Recurring tasks and reminder functionality
- CLI commands and behavior
- Error handling and user messaging

The persistence feature should be transparent to the user - all existing commands and workflows should continue to work exactly as before, with the added benefit that tasks persist across sessions.

## Error Handling

The system must handle the following error conditions gracefully:
- Missing data file: Start with empty task list, show friendly message
- Corrupted data file: Start with empty task list, show friendly message
- Write failures: Log error, continue operation (don't crash)
- Invalid data in file: Skip invalid entries, load valid ones, show warning

No stack traces should be shown to the user. All error messages should be user-friendly and informative.

## Out of Scope

- Adding new features beyond persistence
- Changing command syntax or CLI behavior
- Adding colors, GUI, or external dependencies
- Multi-file storage or cloud synchronization
- Encryption of the data file
- Versioning or backup of the data file
- Concurrent access handling

---

## Ready for Planning

This specification is ready for the planning phase. All requirements are clearly defined and testable.