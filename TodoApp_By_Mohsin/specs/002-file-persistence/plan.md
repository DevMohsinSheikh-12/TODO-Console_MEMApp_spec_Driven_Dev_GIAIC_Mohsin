# Implementation Plan: File Persistence for Todo Evolution

**Branch**: `002-file-persistence` | **Date**: 2026-02-07 | **Spec**: [link](spec.md)
**Input**: Feature specification from `/specs/002-file-persistence/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement single-file JSON persistence (todo_data.json) for the Todo Evolution application so tasks survive restarts, new terminals, etc. The solution will extend the existing InMemoryTodoStore to handle load/save operations while maintaining all existing functionality.

## Technical Context

**Language/Version**: Python 3.13
**Primary Dependencies**: Standard library only (json, pathlib, datetime, atexit, signal)
**Storage**: Single JSON file (todo_data.json) in project root
**Testing**: Manual verification after each implementation step
**Target Platform**: Cross-platform console application
**Project Type**: Single project with modular architecture
**Performance Goals**: Minimal overhead for file I/O operations
**Constraints**: <200ms for save/load operations, graceful handling of file errors
**Scale/Scope**: Single user, local file storage

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Technology & Dependency Compliance**:
- ✅ Verify Python 3.13+ compatibility
- ✅ Confirm UV package management approach
- ✅ Ensure only standard library dependencies unless explicitly approved
- ✅ Check for compliance with preferred modules (dataclasses, typing, datetime, collections, shlex, cmd, json, pathlib, signal, atexit)

**Code Quality & Style Compliance**:
- ✅ Confirm PEP 8 + modern black/ruff defaults adherence
- ✅ Verify full type annotations implementation
- ✅ Ensure Google-style docstrings on all public items
- ✅ Check function length compliance (< 40-50 lines ideal)
- ✅ Validate single responsibility principle implementation
- ✅ Confirm proper naming conventions (snake_case)
- ✅ Verify meaningful variable names without abbreviations
- ✅ Check for robust input validation and user-friendly error messages
- ✅ Ensure no stack traces shown to end user

**Architecture & Design Compliance**:
- ✅ Verify Task dataclass structure compliance with all Phase III fields
- ✅ Confirm file-based persistence approach using `todo_data.json`
- ✅ Check for proper CLI behavior implementation
- ✅ Validate project structure alignment
- ✅ Ensure proper store implementation (PersistentTodoStore)
- ✅ Confirm command loop and parsing implementation
- ✅ Verify graceful shutdown handling with signal/atexit

**Phase Compliance**:
- ✅ Confirm implementation follows the current active phase (Phase III)
- ✅ Verify features align with the appropriate phase requirements
- ✅ Check that all Phase III features (recurring tasks, reminders, file persistence) are properly implemented

## Project Structure

### Documentation (this feature)

```text
specs/002-file-persistence/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
.
├── pyproject.toml
├── README.md
├── qwen.md                   ← prompt templates & usage notes
├── CONSTITUTION.md / .txt
├── todo_data.json            ← persistence file (auto-generated)
├── specs_history/
│   ├── spec_v001.md
│   ├── plan_v001.md
│   └── tasks_v001.md
└── src/
    └── todo_app/
        ├── __init__.py
        ├── main.py           ← entry point
        ├── task.py           ← Task dataclass
        ├── storage.py        ← PersistentTodoStore with file persistence
        ├── cli.py            ← command loop & parsing
        └── utils/
            ├── __init__.py
            └── date_parser.py
```

**Structure Decision**: Single project structure maintained with extension of storage module to include persistence functionality.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [None] | [No violations found] | [All requirements met] |

## Overview

This plan outlines the implementation of file-based persistence for the Todo Evolution application. The goal is to make tasks persistent across application restarts by storing them in a JSON file (`todo_data.json`) in the project root directory. This feature will ensure that users don't lose their tasks when they exit the application, making it suitable for real-world usage.

## Architecture Changes

The existing InMemoryTodoStore will be extended to become a PersistentTodoStore with the following changes:

- Extend the InMemoryTodoStore class to handle load/save operations
- Add `load_from_file(self)` method to load tasks from JSON file
- Add `save_to_file(self)` method to save tasks to JSON file
- Modify constructor to automatically call `load_from_file()` on initialization
- Update all mutating methods to call `save_to_file()` after making changes
- Add graceful shutdown handling using atexit and signal modules

## File Structure

The following files will be modified to implement persistence:

- `src/todo_app/storage.py` ← Main changes: add load_from_file, save_to_file
- `src/todo_app/main.py` ← Optional: register save function with atexit
- `src/todo_app/cli.py` ← Optional: call save after command execution if not already in storage

A new file will be created:
- `todo_data.json` ← Will be created in project root (auto-generated)

## Design Decisions

### Technology Choices

- **Standard Library Only**: Using only json, pathlib, datetime, atexit, and signal modules from Python standard library to maintain compliance with the constitution
- **JSON Format**: Using human-readable JSON with pretty-printing (indent=2) for easy debugging and inspection
- **Single File**: Storing all tasks in a single file (todo_data.json) to simplify the persistence layer
- **Auto-Save Strategy**: Saving after every mutating operation to ensure data integrity

### Serialization Approach

- **DateTime Handling**: Converting datetime objects to ISO format strings when saving and parsing them back to datetime objects when loading
- **Null Value Handling**: Properly handling None values for optional fields during serialization/deserialization
- **ID Management**: Updating the next available ID based on the highest ID in the loaded data

## Serialization/Deserialization Logic

### Saving Tasks to JSON

1. Convert each Task object to a dictionary representation
2. Convert datetime objects to ISO format strings
3. Serialize the list of task dictionaries to JSON with indent=2
4. Write the JSON to the todo_data.json file

### Loading Tasks from JSON

1. Check if todo_data.json exists
2. If file exists, parse JSON content
3. Convert ISO format strings back to datetime objects
4. Create Task objects from the parsed data
5. Populate the internal task storage
6. Update the next available ID based on the highest ID in the loaded data

## Auto-Save Triggers

The system will automatically save tasks in the following scenarios:

- After every mutating operation (add_task, delete_task, update_task, toggle_task_completion, etc.)
- On graceful exit using atexit.register() to register the save function
- Optionally, trap SIGINT (Ctrl+C) with signal.signal to save before exit

## Error Handling

The system will handle the following error conditions gracefully:

- **Missing Data File**: Start with empty task list, show friendly message "No saved tasks found, starting fresh"
- **Corrupted Data File**: Start with empty task list, show friendly message "Saved data appears corrupted, starting fresh"
- **Write Failures**: Log error, continue operation (don't crash)
- **Invalid Data in File**: Skip invalid entries, load valid ones, show warning

No stack traces will be shown to the user. All error messages will be user-friendly and informative.

## Validation Steps

1. **After Implementation**: Add a task → quit → restart app → verify task still there
2. **Corruption Test**: Manually corrupt JSON → restart → should start empty gracefully
3. **Recurring Task Test**: Complete recurring task → quit → restart → next instance should be there
4. **All Existing Functionality**: Verify all Phase I, II, and III features continue to work unchanged

## Out of Scope

- Encryption, versioning of JSON, multi-user support
- Cloud sync, different formats (YAML, pickle, SQLite)
- Changing recurring/reminder logic
- Adding new commands or changing CLI syntax

## Next Steps

1. Break this plan into specific tasks using `/sp.tasks`
2. Implement the PersistentTodoStore with file persistence
3. Test the persistence functionality thoroughly
4. Verify all existing functionality remains intact