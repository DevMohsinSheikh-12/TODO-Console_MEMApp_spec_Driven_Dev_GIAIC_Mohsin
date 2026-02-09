# Quickstart Guide: File Persistence for Todo Evolution

## Overview
This guide provides a quick introduction to the file persistence feature in the Todo Evolution application. Learn how to set up, use, and troubleshoot the persistence functionality.

## Setting Up Persistence

### Prerequisites
- Python 3.13+
- UV package manager
- Standard library only (no external dependencies)

### Initial Setup
1. Clone or download the Todo Evolution application
2. Navigate to the project directory
3. Install dependencies using UV:
   ```bash
   uv sync
   ```
4. Run the application:
   ```bash
   uv run todo-app
   ```

## Using the Persistence Feature

### Adding Tasks
When you add tasks using the `add` command, they are automatically saved to the `todo_data.json` file:

```
todo> add "Complete project proposal" "Draft and review with team" due "2026-02-15" priority high tag work
```

### Modifying Tasks
Any changes to tasks (update, complete, delete) are automatically saved to the file:

```
todo> complete 1
todo> update 1 due "2026-02-20" priority medium
```

### Restarting the Application
When you restart the application, all your tasks will be loaded from the `todo_data.json` file:

```
todo> quit
# Later...
uv run todo-app
todo> list
# Your tasks will be displayed
```

## File Structure

### todo_data.json
The persistence file is located in the project root directory and contains:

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
    }
  ]
}
```

## Troubleshooting

### Missing Data File
If the `todo_data.json` file doesn't exist when you start the application, it will start with an empty task list and display the message: "No saved tasks found, starting fresh".

### Corrupted Data File
If the `todo_data.json` file contains invalid JSON, the application will start with an empty task list and display the message: "Saved data appears corrupted, starting fresh".

### Manual File Recovery
If your data file becomes corrupted:
1. Close the application
2. Backup the corrupted file
3. Delete or fix the `todo_data.json` file
4. Restart the application

## Common Commands

- `list` - View all tasks (loads from file automatically)
- `add "title" ["description"]` - Add a new task (saves to file automatically)
- `update <id> [title "new title"] [desc "new description"]` - Update a task (saves to file automatically)
- `delete <id>` - Delete a task (saves to file automatically)
- `complete <id>` - Mark a task as complete (saves to file automatically)
- `quit` - Exit the application (saves all tasks to file)

## Development Tips

### Testing Persistence
To verify that persistence is working:
1. Add a task
2. Quit the application
3. Restart the application
4. Use `list` to verify the task is still there

### Debugging
The `todo_data.json` file is human-readable, so you can inspect it directly to verify that tasks are being saved correctly.

## Error Handling

The application handles file errors gracefully:
- If it can't read the file, it starts with an empty list
- If it can't write to the file, it logs an error but continues running
- No stack traces are shown to the user