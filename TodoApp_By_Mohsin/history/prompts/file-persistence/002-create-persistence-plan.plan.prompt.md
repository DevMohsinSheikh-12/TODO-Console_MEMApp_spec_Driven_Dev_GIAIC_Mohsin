---
id: "phr-002-file-persistence-plan"
title: "File Persistence Plan for Todo Evolution"
stage: "plan"
feature: "file-persistence"
date: "2026-02-07"
author: "Qwen"
reviewers: []
status: "completed"
tags: ["planning", "persistence", "todo-evolution"]
---

# File Persistence Plan for Todo Evolution

## PROMPT_TEXT

Execute the implementation planning workflow using the plan template to generate design artifacts.

/sp.plan Create the technical implementation plan for adding File Persistence to Phase III of Todo Evolution.

Base documents (follow strictly):
- Latest constitution v1.3.0 — especially Phase III File Persistence rules, single todo_data.json, auto-load/save, graceful fallback, atexit usage
- The most recent specification document for persistence (likely spec_v003.md or similar in specs_history/)

Current state:
- Phase I + Phase II fully working (add/delete/update/list/complete/due/priority/tags/search/filter/sort)
- Recurring tasks and console reminders already implemented or in progress
- App is currently pure in-memory → this plan adds persistence on top without changing existing behavior

Objective:
Implement single-file JSON persistence (todo_data.json) so tasks survive restarts, new terminals, etc.

Key planning elements to cover:

1. High-level architecture changes
   - Extend InMemoryTodoStore to handle load/save
   - No new major classes needed — keep modular
   - Use atexit for exit saving + call save after every mutation

2. File & folder structure (confirm & extend)
   - New file at root: todo_data.json (will be git-ignored or .gitignore'd if preferred)
   - Existing files to modify:
     src/todo_app/
     ├── storage.py       ← main changes: add load_from_file, save_to_file
     ├── main.py          ← optional: import atexit and register save
     ├── cli.py           ← optional: call save after command execution if not already in storage
   - No new modules required

3. Technology decisions
   - stdlib only: json, pathlib.Path, datetime.fromisoformat / isoformat, atexit, typing
   - JSON serialization: default=str for datetime → saves as ISO strings
   - Deserialization: custom logic to rebuild Task objects from dict (handle None fields)
   - File path: Path("todo_data.json").resolve() for reliability

4. Detailed design per component
   - load_from_file(self):
     - if not file.exists(): return (start empty)
     - try: json.load → for each dict create Task(...) with proper type conversion
     - update self.next_id = max(task.id for task in self.tasks) + 1 if tasks else 1
     - except (JSONDecodeError, FileNotFoundError, KeyError): log message, start empty
   - save_to_file(self):
     - data = [task.__dict__ for task in self.tasks]
     - for item in data: item['created_at'] = item['created_at'].isoformat() if item['created_at'] else None (same for due_at, last_completed)
     - with open(...) as f: json.dump(data, f, indent=2, default=str)
   - Auto-save triggers:
     - After every mutating method in storage.py (add_task, delete_task, toggle_complete, set_due, set_priority, add_tag, set_recurrence, reschedule_recurring, etc.)
     - On exit: atexit.register(self.save_to_file)
     - Optional: trap SIGINT (Ctrl+C) with signal.signal to save before exit
   - Error handling: never crash app — print friendly message and continue

5. CLI integration
   - No syntax changes required — existing commands stay identical
   - On startup: tasks auto-loaded → 'list' shows previous tasks immediately
   - Optional bonus commands: 'save' (force save now), 'reload' (force reload from file)

6. Implementation guidelines for Qwen
   - Prefer full-file regeneration for storage.py since structure changes
   - Keep type hints complete (Optional[datetime], etc.)
   - Add docstrings explaining persistence behavior
   - Small helper functions for serialization/deserialization

7. Validation & testing approach
   - After implement: add task → quit → restart app → verify task still there
   - Test corruption: manually corrupt JSON → restart → should start empty gracefully
   - Test recurring + persistence: complete recurring task → quit → restart → next instance should be there

8. Out of scope
   - Encryption, versioning of JSON, multi-user
   - Cloud sync, different formats (YAML, pickle, SQLite)
   - Changing recurring/reminder logic

Output format:
- Clean Markdown (plan_v003.md or next version)
- Headings: Overview, Architecture Changes, File Structure, Design Decisions, Serialization/Deserialization Logic, Auto-Save Triggers, Error Handling, Validation Steps, Out of Scope, Next Steps (point to /tasks)
- Include code block with proposed project tree + example JSON snippet
- Precise and directly usable for breaking into tasks

Generate the full content of the plan document in a markdown code block.

## RESPONSE_TEXT

I have successfully created the technical implementation plan for adding File Persistence to Phase III of Todo Evolution. Here's what was accomplished:

1. Created the implementation plan at `C:\Users\hp\speckit-project\TODO_Alex\specs\002-file-persistence\plan.md`
2. Created the research document at `C:\Users\hp\speckit-project\TODO_Alex\specs\002-file-persistence\research.md`
3. Created the data model document at `C:\Users\hp\speckit-project\TODO_Alex\specs\002-file-persistence\data-model.md`
4. Created the quickstart guide at `C:\Users\hp\speckit-project\TODO_Alex\specs\002-file-persistence\quickstart.md`

The implementation plan includes:
- Overview of the persistence feature
- Architecture changes to extend InMemoryTodoStore
- File structure modifications
- Design decisions for technology choices
- Serialization/deserialization logic
- Auto-save triggers
- Error handling strategies
- Validation steps
- Out of scope items
- Next steps

The research document covers important topics like JSON serialization, safe file operations, error handling, and signal handling.

The data model document details the Task entity structure and JSON serialization format.

The quickstart guide provides instructions for setting up and using the persistence feature.

All documents are comprehensive and ready to guide the implementation process.