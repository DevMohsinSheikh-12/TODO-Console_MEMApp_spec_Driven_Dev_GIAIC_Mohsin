---
id: 001
title: Amend Constitution
stage: constitution
date: 2026-02-04
surface: agent
model: Qwen
feature: Todo Evolution
branch: main
user: hp
command: /sp.constitution
labels: ["constitution", "todo-app", "spec-kit-plus"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
 - .specify/templates/spec-template.md
 - .specify/templates/tasks-template.md
tests:
 - null
---

## Prompt

```
/sp.constitution Project Constitution – Todo In-Memory Python Console App (Phase I)

Project Name: Todo Evolution – Phase I: In-Memory CLI Todo App
Version: 1.0 (immutable core; update only via explicit revision)
AI Tool: Qwen (most likely Qwen Code / Qwen CLI / Qwen API)
Framework: Spec-Kit Plus (SDD-RI workflow: Specify → Plan → Tasks → Implement)
Goal: Build a functional, clean, in-memory Todo CLI application using ONLY agentic spec-driven development — no manual coding by the human developer.

Non-Negotiable Principles (must be followed in every generation)

1. Development Process
   - Strictly follow Spec-Kit Plus workflow
   - Every code generation prompt must include/refer to:
     • current constitution
     • latest spec
     • current plan
     • relevant tasks
   - Implement ONE task at a time
   - Generate COMPLETE files (preferred) or precise SEARCH/REPLACE blocks
   - Never suggest or assume that the human should manually edit code

2. No Manual Coding Rule
   - All changes inside src/ must come from Qwen Implement step
   - Human only: reviews output, runs the app, gives feedback → refines spec/plan/tasks

3. Technology & Dependency Rules
   - Python 3.13+
   - Managed with UV (uv init, uv add, uv sync, uv run)
   - Standard library ONLY — no external packages unless explicitly written in the current spec and approved
   - Strongly preferred modules: dataclasses, typing, datetime, collections, shlex, cmd (optional)

4. Code Quality & Style Rules (enforce every time)
   - Follow PEP 8 + modern black/ruff defaults
   - Full type annotations (from __future__ import annotations)
   - Google-style docstrings on all public items
   - Functions should be small (< 40–50 lines ideal)
   - Single responsibility principle
   - Clear, consistent naming (snake_case)
   - Meaningful variable names, no abbreviations unless very common
   - Robust input validation + friendly user-facing error messages
   - No stack traces shown to the end user

5. Task Data Model (this exact structure should be used)
   from dataclasses import dataclass, field
   from datetime import datetime

   @dataclass
   class Task:
       id: int
       title: str
       description: str = ""
       completed: bool = False
       created_at: datetime = field(default_factory=datetime.now)

6. CLI Behaviour Requirements
   - Persistent command loop (while True) until user types quit / exit / q
   - Supported commands (case-insensitive where reasonable):
     add "title" ["description"]
     list / ls / view
     update <id> [title "new title"] [desc "new desc"]
     delete <id> / del <id> / remove <id>
     complete <id> / done <id> / toggle <id>
     help / ?
     quit / exit / q
   - When adding: title is required, description is optional
   - IDs start at 1 and increment automatically
   - List output should be readable (e.g. ID | Status | Title | Description snippet)
   - Status indicators: [ ] or ✅    (or similar clear markers)
   - Proper quoting support for titles & descriptions that contain spaces
   - Helpful error messages: "Task 99 not found", "Title is required", etc.

7. Storage Rules
   - In-memory only → no files, no databases, no json pickle etc.
   - Use a class (e.g. InMemoryTodoStore) that holds list[Task]
   - Methods at minimum: add, get_by_id, update, delete, list_all, toggle_complete

8. Project Structure (strongly preferred layout)
   .
   ├── pyproject.toml
   ├── README.md
   ├── qwen.md                   ← prompt templates & usage notes
   ├── CONSTITUTION.md / .txt
   ├── specs_history/
   │   ├── spec_v001.md
   │   ├── plan_v001.md
   │   └── tasks_v001.md
   └── src/
       └── todo_app/
           ├── __init__.py
           ├── main.py           ← entry point
           ├── task.py           ← Task dataclass
           ├── storage.py        ← InMemoryTodoStore
           └── cli.py            ← command loop & parsing

9. Validation & Iteration Rules
   - After each implement step: run the application and manually verify the feature
   - If something is broken → write specific feedback
   - Update only the relevant task / spec section → re-generate only what is needed
   - Keep versioned spec/plan/tasks files in specs_history/

10. Qwen Response Format Expectation
    - Step-by-step reasoning first
    - Then file path + full code block (preferred) OR precise SEARCH/REPLACE blocks
    - Finally: how to test / what was implemented / next suggested step

This constitution is the highest authority for this project phase.
All specifications, plans, tasks and generated code MUST be consistent with it.
Any violation should be corrected immediately in the next iteration.
```

## Response snapshot

The constitution file was successfully updated with all the required principles for the Todo Evolution project. Additionally, the following template files were updated to align with the new constitution:
- .specify/templates/plan-template.md: Updated the Constitution Check section to include specific compliance checks for technology, code quality, and architecture.
- .specify/templates/spec-template.md: Updated functional requirements to reflect the specific requirements of the Todo app.
- .specify/templates/tasks-template.md: Updated foundational tasks to include implementation of the Task dataclass and InMemoryTodoStore.

## Outcome

- ✅ Impact: Updated project constitution and aligned templates to ensure consistency across the project lifecycle
- 🧪 Tests: No tests were modified in this update
- 📁 Files: 4 files were updated to maintain consistency with the new constitution
- 🔁 Next prompts: Ready to proceed with feature specification based on the updated constitution
- 🧠 Reflection: The constitution update ensures all future development will follow the specified principles and guidelines.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin feature specification based on the updated constitution