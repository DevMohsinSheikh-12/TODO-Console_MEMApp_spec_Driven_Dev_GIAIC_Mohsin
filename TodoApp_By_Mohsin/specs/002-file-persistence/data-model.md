# Data Model: File Persistence for Todo Evolution

## Overview
This document describes the data model for the file persistence feature in the Todo Evolution application. It details the structure of the Task entity and how it will be serialized to and from JSON format.

## Task Entity

### Fields
The Task entity contains the following fields:

- **id** (int): Unique identifier for the task (auto-incremented from 1)
- **title** (str): Required title of the task
- **description** (str): Optional description of the task (default empty string)
- **completed** (bool): Boolean indicating if the task is completed (default False)
- **created_at** (datetime): Timestamp when the task was created
- **due_at** (Optional[datetime]): Optional datetime for when the task is due (default None)
- **priority** (Literal["high", "medium", "low"]): Priority level of the task (default "medium")
- **tags** (list[str]): List of string tags associated with the task (default empty list)
- **recurrence** (Optional[str]): Optional recurrence pattern for the task (e.g. "DAILY", "WEEKLY", "MONTHLY", "EVERY 3 DAYS"; default None)
- **last_completed** (Optional[datetime]): Optional datetime when the task was last completed (default None)
- **reminder_triggered** (bool): Boolean indicating if the reminder has been triggered (default False)

### Relationships
The Task entity is self-contained and does not have explicit relationships with other entities.

### Validation Rules
- `id` must be a positive integer
- `title` must be a non-empty string
- `priority` must be one of "high", "medium", or "low"
- `tags` must be a list of strings
- `recurrence` must be a valid recurrence pattern or None

## JSON Serialization Format

### Serialized Task Object
Each Task object will be serialized to a JSON object with the following structure:

```json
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
```

### Task Array Structure
The entire task list will be stored in a JSON object with a "tasks" property containing an array of task objects:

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

## State Transitions

### Task Creation
1. A new Task object is created with an auto-incremented ID
2. The `created_at` field is set to the current datetime
3. The `completed` field is set to False by default
4. The task is added to the internal storage
5. The task list is saved to the JSON file

### Task Completion
1. The `completed` field is toggled to True
2. The `last_completed` field is set to the current datetime
3. The task list is saved to the JSON file

### Task Modification
1. The appropriate fields are updated
2. The task list is saved to the JSON file

### Task Deletion
1. The task is removed from the internal storage
2. The task list is saved to the JSON file

## Data Integrity Considerations

### ID Management
- The next available ID is determined by finding the highest ID in the loaded data and adding 1
- IDs are never reused after a task is deleted

### Datetime Handling
- All datetime objects are serialized to ISO format strings when saving
- All datetime strings are parsed back to datetime objects when loading
- Null datetime values are represented as null in JSON

### Error Recovery
- If the JSON file is corrupted, the application starts with an empty task list
- Invalid task entries in the JSON file are skipped during loading
- The application continues to function even if file operations fail