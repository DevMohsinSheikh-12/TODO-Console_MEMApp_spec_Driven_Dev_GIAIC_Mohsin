# Todo Evolution - Phase III: File Persistence & Advanced Features

## Overview
This is a comprehensive console-based todo application built with Python 3.13+ featuring file persistence and advanced task management capabilities. The application allows users to manage their tasks through a command-line interface with the following capabilities:
- Add new tasks with title, description, due dates, priorities, tags, and recurrence
- View/list all tasks with status indicators
- Update existing tasks by ID
- Delete tasks by ID
- Mark tasks as complete/incomplete
- File-based persistence with automatic save/load
- Recurring tasks and time-based reminders

## Features
- Persistent REPL-style command-line interface
- Support for quoted arguments (titles and descriptions can contain spaces)
- Clean, readable output format
- User-friendly error messages
- Auto-incrementing task IDs
- File persistence with auto-save on changes and graceful exit
- Due dates, priorities, tags, search, filter, and sort capabilities
- Recurring tasks with customizable intervals
- Time-based reminders

## Commands
- `add "title" ["description"] [due "date"] [priority level] [tag label1 label2...]` - Add a new task
- `list`/`ls`/`view` - List all tasks
- `update <id> [title "new title"] [desc "new description"] [due "date"] [priority level] [addtag label] [deltag label]` - Update task
- `delete <id>`/`del <id>`/`remove <id>` - Delete task
- `complete <id>`/`done <id>`/`toggle <id>` - Toggle completion status
- `search <keyword>` - Search tasks by keyword
- `filter [status:done|pending] [priority:high|medium|low] [tag:label] [due:today|overdue|this-week]` - Filter tasks
- `sort <criteria> [reverse|desc]` - Sort tasks by criteria (created, due, priority, title)
- `help` - Show usage examples
- `quit`/`exit`/`q` - Exit application

## Setup and Installation

1. Ensure you have Python 3.13+ installed
2. Install UV package manager if not already installed:
   ```
   pip install uv
   ```
3. Clone the repository and navigate to the project directory
4. Install dependencies:
   ```
   uv sync
   ```
5. Run the application:
   ```
   uv run todo-app
   ```

## Architecture
The application follows a modular architecture with clear separation of concerns:
- `task.py`: Defines the Task dataclass with all Phase III fields
- `storage.py`: Implements PersistentTodoStore with file persistence and CRUD operations
- `cli.py`: Handles command parsing and REPL loop
- `main.py`: Entry point for the application
- `utils/date_parser.py`: Utility for parsing various date formats

## Development
This project was developed using 100% agentic development with Qwen + Spec-Kit Plus following the Specify → Plan → Tasks → Implement workflow.

## Project Phases

### Phase I – Basic Level (Completed & Locked)
Add, Delete, Update (title/desc), List, Mark Complete — all working

### Phase II – Intermediate Level (Completed & Locked)
Due Dates, Priorities (high/medium/low), Tags, Search, Filter, Sort — all working

### Phase III – Advanced & Persistent (Current Active Phase)

1. **Recurring Tasks** — already implemented or in progress
   - daily, weekly, monthly, custom intervals
   - auto-reschedule on completion

2. **Due Dates & Time Reminders** — already implemented or in progress
   - console alerts, beep, non-blocking

3. **File Persistence** ← **NEW OFFICIAL FEATURE**
   - Single file: `todo_data.json` in project root
   - Auto-load on startup
   - Auto-save on every change (add, delete, update, complete, etc.)
   - Auto-save on graceful exit (Ctrl+C / quit command)
   - If file missing or corrupted → start with empty list (no crash)
   - Human-readable JSON (pretty-printed with indent=2)
   - All datetime fields saved as ISO format strings (e.g. "2026-02-07T14:30:00")