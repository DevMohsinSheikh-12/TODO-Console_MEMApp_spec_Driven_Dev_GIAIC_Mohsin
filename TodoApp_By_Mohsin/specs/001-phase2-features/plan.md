# Implementation Plan: Phase II - Enhanced Todo Features

**Branch**: `001-phase2-features` | **Date**: 2026-02-06 | **Spec**: [link]
**Input**: Feature specification from `/specs/001-phase2-features/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Extend the existing Todo Evolution application with Phase II features: due dates, priorities & tags, search & filter, and sort capabilities. The implementation will enhance the existing Task dataclass, extend the InMemoryTodoStore with new methods, and significantly expand the CLI to support new commands and parsing requirements. All Phase I functionality will be preserved while adding new capabilities.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (dataclasses, typing, datetime, collections, shlex, cmd, functools, operator)
**Storage**: In-memory only (no file/database persistence)
**Testing**: pytest or manual verification
**Target Platform**: Cross-platform console application
**Project Type**: Single project with modular architecture
**Performance Goals**: Sub-second response for all operations (given in-memory storage)
**Constraints**: <200ms for search/filter/sort operations, maintain CLI responsiveness
**Scale/Scope**: Up to 1000 tasks in memory

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Technology & Dependency Compliance**:
- Verify Python 3.13+ compatibility ✅
- Confirm UV package management approach ✅
- Ensure only standard library dependencies unless explicitly approved ✅
- Check for compliance with preferred modules (dataclasses, typing, datetime, collections, shlex, cmd) ✅

**Code Quality & Style Compliance**:
- Confirm PEP 8 + modern black/ruff defaults adherence ✅
- Verify full type annotations implementation ✅
- Ensure Google-style docstrings on all public items ✅
- Check function length compliance (< 40-50 lines ideal) ✅
- Validate single responsibility principle implementation ✅
- Confirm proper naming conventions (snake_case) ✅
- Verify meaningful variable names without abbreviations ✅
- Check for robust input validation and user-friendly error messages ✅
- Ensure no stack traces shown to end user ✅

**Architecture & Design Compliance**:
- Verify Task dataclass structure compliance with extensions ✅
- Confirm in-memory storage approach (no files/databases) ✅
- Check for proper CLI behavior implementation with new commands ✅
- Validate project structure alignment ✅
- Ensure proper store implementation (InMemoryTodoStore) with new methods ✅
- Confirm command loop and parsing implementation with enhanced capabilities ✅

**Phase Compliance**:
- Confirm implementation follows the current active phase (Phase II) ✅
- Verify features align with the appropriate phase requirements ✅
- Check that no advanced features are implemented before basic ones ✅

## Project Structure

### Documentation (this feature)

```text
specs/001-phase2-features/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── todo_app/
│   ├── __init__.py
│   ├── main.py           # Entry point (unchanged)
│   ├── task.py           # Extended Task dataclass with due_at, priority, tags
│   ├── storage.py        # Extended InMemoryTodoStore with new methods
│   └── cli.py            # Extended CLI with new commands and parsing
└── specs/                # Specifications directory
    └── 001-phase2-features/
        └── spec.md       # Feature specification
```

**Structure Decision**: Single project structure maintained with enhanced modules to support Phase II features

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |

## Phase 0: Research

### Decision: Date Parsing Strategy
**Rationale**: Need to parse various date formats without external dependencies. Will use datetime.strptime with common formats and fallback to natural language parsing if possible.
**Alternatives considered**: 
- External library (dateutil) - rejected due to stdlib constraint
- Simple regex patterns - insufficient for natural language dates
- Fixed format only - too restrictive for user experience

### Decision: Command Parsing Enhancement
**Rationale**: Existing shlex-based parsing needs to handle more complex optional arguments in flexible orders. Will extend the current parsing logic to support named parameters.
**Alternatives considered**:
- argparse - not suitable for interactive CLI
- pyparsing - external dependency, stdlib constraint
- Custom recursive descent - overkill for this use case

### Decision: Tag Storage and Syntax
**Rationale**: Tags will be stored as a simple list[str] and added/removed via addtag/deltag syntax in update command.
**Alternatives considered**:
- Dictionary tags - overcomplicated for this use case
- Tag objects with metadata - unnecessary complexity
- Space-separated tags in quotes - harder to parse than separate arguments

## Phase 1: Design & Data Model

### Data Model Extension

#### Task Entity
```python
from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal, Optional

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    due_at: Optional[datetime] = None
    priority: Literal["high", "medium", "low"] = "medium"
    tags: list[str] = field(default_factory=list)
```

#### Validation Rules
- `due_at`: Must be a valid datetime or None
- `priority`: Must be one of "high", "medium", "low" (case-insensitive, normalized to lowercase)
- `tags`: List of non-empty strings, duplicates removed

### API Contracts (CLI Commands)

#### Extended Add Command
- `add "title" ["description"] [due "date"] [priority "level"] [tag "label1" "label2"...]`
- Examples: 
  - `add "Buy groceries" due 2025-12-25 priority high tag shopping urgent`
  - `add "Team meeting" "Weekly sync" due "tomorrow 2pm" priority medium`

#### Extended Update Command
- `update <id> [title "new title"] [desc "new description"] [due "date"] [priority "level"] [addtag "label"] [deltag "label"]`
- Examples:
  - `update 1 due "next friday" priority low addtag personal`
  - `update 2 deltag work addtag home`

#### New Search Command
- `search <keyword>`
- Finds tasks with keyword in title or description (case-insensitive)

#### New Filter Command
- `filter [status:done|pending] [priority:high|medium|low] [tag:label] [due:today|overdue|this-week|after:date|before:date]`
- Examples:
  - `filter status:pending priority:high`
  - `filter due:overdue tag:urgent`
  - `filter due:this-week`

#### New Sort Command
- `sort <criteria> [reverse|desc]`
- Criteria: created, due, priority, title
- Examples:
  - `sort due`
  - `sort priority desc`
  - `sort title reverse`

#### Extended List Command
- Shows additional columns: Due, Priority, Tags
- Format: `ID | Status | Title | Due | Prio | Tags | Description`

## Quickstart Guide for Phase II Features

### Setting Due Dates
```
# Add task with due date
todo> add "Submit report" due 2025-12-31

# Update task with due date
todo> update 1 due "tomorrow 5pm"
```

### Managing Priorities and Tags
```
# Add task with priority and tags
todo> add "Fix bug" priority high tag urgent work

# Update task priority and tags
todo> update 1 priority low addtag later deltag urgent
```

### Searching and Filtering
```
# Search for tasks containing keyword
todo> search "meeting"

# Filter tasks by various criteria
todo> filter status:pending priority:high
todo> filter due:overdue
todo> filter tag:work
```

### Sorting Tasks
```
# Sort tasks by different criteria
todo> sort due
todo> sort priority desc
todo> sort title
```

## Implementation Notes

### Task Dataclass Extension
- Extend the existing Task dataclass with new fields: due_at, priority, tags
- Add validation methods to ensure data integrity
- Update string representation to include new fields

### InMemoryTodoStore Enhancements
- Add methods for setting due dates, priorities, and managing tags
- Implement search functionality using string containment
- Implement filter functionality with multiple criteria
- Implement sort functionality with configurable criteria
- Maintain backward compatibility with existing methods

### CLI Enhancements
- Extend command parsing to handle optional named parameters
- Add new command handlers for search, filter, and sort
- Update list output format to include new columns
- Add validation and error handling for new features
- Update help command to document new functionality

## Validation Strategy

### Unit Testing
- Test each new method in InMemoryTodoStore individually
- Test command parsing with various input combinations
- Test edge cases like invalid dates, unknown priorities, etc.

### Integration Testing
- Test complete workflows combining multiple features
- Verify backward compatibility with Phase I functionality
- Test error handling and user-friendly messages

### User Acceptance Testing
- Verify all new commands work as specified
- Confirm output format is readable and informative
- Ensure performance remains acceptable with larger task lists

## Out of Scope

- File persistence (JSON, pickle, database)
- Recurring tasks and reminders (Phase III)
- GUI or web interface
- Authentication or multi-user support
- Colorized output (unless simple ANSI codes without dependencies)
- Advanced search operators (regex, boolean logic)

## Next Steps

1. Break this plan into specific implementation tasks using `/sp.tasks`
2. Implement the extended Task dataclass
3. Enhance InMemoryTodoStore with new methods
4. Extend CLI with new commands and parsing logic
5. Test all functionality to ensure Phase I compatibility