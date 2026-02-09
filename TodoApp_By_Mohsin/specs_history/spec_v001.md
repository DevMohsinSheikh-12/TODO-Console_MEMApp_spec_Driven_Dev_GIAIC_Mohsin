# Feature Specification: Todo CLI Application

**Feature Branch**: `1-todo-cli-app`
**Created**: 2026-02-04
**Status**: Draft
**Input**: User description: "Create the initial specification document (spec_v001.md or similar) for the following project: Project: Todo Evolution – Phase I Type: In-Memory Python Console Todo Application Development style: 100% agentic / spec-driven development using Qwen + Spec-Kit Plus Core rule: No manual coding allowed by the human developer Must implement exactly these 5 basic features: 1. Add a new task (with required title and optional description) 2. View / List all tasks (showing ID, status, title, description snippet, creation time) 3. Update an existing task (modify title and/or description by ID) 4. Delete a task by ID 5. Mark a task as complete / incomplete (toggle status by ID) Key constraints and non-negotiable requirements: - Python 3.13+ - Managed with UV (uv init, uv sync, uv run) - Standard library only — no external dependencies - Tasks stored only in memory (lost when program exits) - Use dataclass for Task with at minimum: id (int, auto-increment from 1), title (str), description (str default ""), completed (bool default False), created_at (datetime) - Persistent REPL-style command-line interface (loop until user types quit/exit) - Commands should support (case insensitive where sensible): - add "Buy milk" "From the shop tomorrow" - list / ls / view - update 3 title "Buy oat milk" desc "Urgent" - delete 5 / del 5 / remove 5 - complete 2 / done 2 / toggle 2 - help (show usage examples) - quit / exit / q - Proper handling of quoted arguments (titles and descriptions can contain spaces) - Nice readable output for list command (example columns: ID | Status | Title | Description | Created) - Status shown as [ ] Pending or ✓ Done (or similar clear symbols) - Clear, friendly error messages (e.g. "No task with ID 99", "Title is required when adding", "Invalid command") - Help command should show syntax examples for each command Project structure expectation (reference in the spec): - pyproject.toml - README.md (with setup + run instructions) - qwen.md (Qwen prompt templates and usage) - CONSTITUTION.md / .txt - specs_history/ (for versioned spec, plan, tasks files) - src/todo_app/ - __init__.py - main.py # entry point - task.py # Task dataclass - storage.py # InMemoryTodoStore class with CRUD methods - cli.py # command parsing and REPL loop Tone & style of the specification document: - Clear, structured, numbered sections - Use markdown formatting (headings, lists, code blocks) - Be precise and unambiguous — this spec will be referenced in every future plan/tasks/implement step - Do NOT include any code implementation yet — only describe WHAT the system should do, not HOW (leave HOW for the plan and implement phases) - End with a short "Out of scope for Phase I" section (examples: persistence, priorities, due dates, categories, search, colors, web UI, authentication, etc.) Output the full content of spec_v001.md (or equivalent filename) in a markdown code block so it can be directly saved."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add New Tasks (Priority: P1)

Users need to be able to add new tasks to their todo list with a required title and optional description.

**Why this priority**: This is the foundational functionality that enables all other features. Without the ability to add tasks, the application has no value.

**Independent Test**: Can be fully tested by adding tasks with various titles and descriptions, verifying they appear in the list command output.

**Acceptance Scenarios**:

1. **Given** user wants to add a task with title only, **When** user types `add "Buy groceries"`, **Then** a new task appears in the list with ID 1, title "Buy groceries", and default values for other fields
2. **Given** user wants to add a task with title and description, **When** user types `add "Buy groceries" "From the market tomorrow"`, **Then** a new task appears in the list with ID 2, title "Buy groceries", and description "From the market tomorrow"
3. **Given** user attempts to add a task without a title, **When** user types `add`, **Then** an error message "Title is required when adding" is displayed

---

### User Story 2 - View All Tasks (Priority: P1)

Users need to view all tasks in a readable format showing ID, status, title, description, and creation time.

**Why this priority**: Essential for users to see their tasks and verify other operations have worked correctly.

**Independent Test**: Can be fully tested by adding tasks and then viewing the list to confirm they appear correctly formatted.

**Acceptance Scenarios**:

1. **Given** there are tasks in the system, **When** user types `list`, `ls`, or `view`, **Then** all tasks are displayed in a readable table format with columns: ID, Status, Title, Description, Created
2. **Given** there are no tasks in the system, **When** user types `list`, **Then** a message "No tasks found" is displayed
3. **Given** there are completed and pending tasks, **When** user types `list`, **Then** completed tasks show with a checkmark ✓ and pending tasks show with an empty box [ ]

---

### User Story 3 - Update Existing Tasks (Priority: P2)

Users need to modify existing tasks by changing the title and/or description using the task ID.

**Why this priority**: Allows users to refine their tasks after creation, improving usability.

**Independent Test**: Can be fully tested by adding a task, updating it, and verifying the changes appear when viewing the list.

**Acceptance Scenarios**:

1. **Given** a task exists with ID 1, **When** user types `update 1 title "New title"`, **Then** the task's title is updated to "New title"
2. **Given** a task exists with ID 1, **When** user types `update 1 desc "New description"`, **Then** the task's description is updated to "New description"
3. **Given** a task exists with ID 1, **When** user types `update 1 title "New title" desc "New description"`, **Then** both the title and description are updated
4. **Given** no task exists with ID 99, **When** user types `update 99 title "New title"`, **Then** an error message "No task with ID 99" is displayed

---

### User Story 4 - Delete Tasks (Priority: P2)

Users need to remove tasks they no longer need using the task ID.

**Why this priority**: Essential for managing the todo list and removing completed or irrelevant tasks.

**Independent Test**: Can be fully tested by adding tasks, deleting one, and verifying it no longer appears in the list.

**Acceptance Scenarios**:

1. **Given** a task exists with ID 1, **When** user types `delete 1`, `del 1`, or `remove 1`, **Then** the task is removed from the system
2. **Given** no task exists with ID 99, **When** user types `delete 99`, **Then** an error message "No task with ID 99" is displayed
3. **Given** a task exists with ID 1, **When** user deletes it and then views the list, **Then** the task no longer appears in the list

---

### User Story 5 - Mark Tasks Complete/Incomplete (Priority: P2)

Users need to mark tasks as complete or toggle their completion status using the task ID.

**Why this priority**: Core functionality for tracking task completion, which is the primary purpose of a todo application.

**Independent Test**: Can be fully tested by adding a task, marking it complete, and verifying the status changes in the list view.

**Acceptance Scenarios**:

1. **Given** a pending task exists with ID 1, **When** user types `complete 1`, `done 1`, or `toggle 1`, **Then** the task's status changes to completed (✓)
2. **Given** a completed task exists with ID 1, **When** user types `complete 1`, `done 1`, or `toggle 1`, **Then** the task's status changes back to pending ([ ])
3. **Given** no task exists with ID 99, **When** user types `complete 99`, **Then** an error message "No task with ID 99" is displayed

---

### Edge Cases

- What happens when a user enters invalid command syntax? The system should display a helpful error message.
- How does the system handle quoted arguments with spaces? The system should properly parse quoted titles and descriptions.
- What happens when the task list becomes very large? The system should continue to function normally despite the in-memory constraint.
- How does the system handle special characters in titles and descriptions? The system should accept and display special characters correctly.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST follow Spec-Kit Plus workflow (Specify → Plan → Tasks → Implement)
- **FR-002**: System MUST be implemented in Python 3.13+ using only standard library dependencies
- **FR-003**: System MUST use UV for package management
- **FR-004**: System MUST implement the specified Task dataclass structure with id, title, description, completed, and created_at fields
- **FR-005**: System MUST provide CLI interface with commands: add, list, update, delete, complete, help, quit
- **FR-006**: System MUST store tasks in-memory only (no file/database persistence)
- **FR-007**: System MUST use proper type annotations and Google-style docstrings
- **FR-008**: System MUST follow PEP 8 style guidelines with snake_case naming
- **FR-009**: System MUST provide user-friendly error messages without showing stack traces
- **FR-010**: System MUST implement an InMemoryTodoStore with add, get_by_id, update, delete, list_all, toggle_complete methods
- **FR-011**: System MUST support adding tasks with required title and optional description
- **FR-012**: System MUST display tasks in a readable table format with ID, Status, Title, Description, and Created columns
- **FR-013**: System MUST allow updating task title and/or description by ID
- **FR-014**: System MUST allow deleting tasks by ID
- **FR-015**: System MUST allow toggling task completion status by ID
- **FR-016**: System MUST handle quoted arguments properly (titles and descriptions with spaces)
- **FR-017**: System MUST provide a persistent REPL-style command loop until user exits
- **FR-018**: System MUST provide a help command showing syntax examples for each command
- **FR-019**: System MUST display clear status indicators (e.g., [ ] for pending, ✓ for completed)
- **FR-020**: System MUST display friendly error messages for invalid operations

### Key Entities *(include if feature involves data)*

- **Task**: Represents a single todo item with id (int, auto-increment from 1), title (str), description (str default ""), completed (bool default False), created_at (datetime)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task in under 10 seconds with clear feedback
- **SC-002**: Users can view all tasks with clear status indicators and formatting
- **SC-003**: Users can update task details by ID with immediate reflection in the list
- **SC-004**: Users can delete tasks by ID with confirmation of removal
- **SC-005**: Users can toggle task completion status with immediate visual feedback
- **SC-006**: 95% of user commands result in successful operations without system crashes
- **SC-007**: Users can successfully use quoted arguments containing spaces in titles and descriptions
- **SC-008**: Users can exit the application cleanly using quit/exit/q commands

## Out of scope for Phase I

- Persistence to files or databases
- Task priorities or due dates
- Categories or tagging system
- Search functionality
- Color-coded UI
- Web interface
- Mobile application
- Authentication or user accounts
- Sharing tasks between users
- Recurring tasks
- Email notifications
- Advanced filtering or sorting