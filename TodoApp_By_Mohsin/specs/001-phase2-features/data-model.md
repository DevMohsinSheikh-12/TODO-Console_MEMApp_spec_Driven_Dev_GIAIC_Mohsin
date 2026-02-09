# Data Model for Phase II - Enhanced Todo Features

## Task Entity

### Definition
The Task entity extends the Phase I implementation with additional fields for organization and usability features.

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

### Fields
- `id`: Unique identifier for the task (auto-incremented from 1)
- `title`: Required title of the task
- `description`: Optional description of the task (default empty string)
- `completed`: Boolean indicating if the task is completed (default False)
- `created_at`: Timestamp when the task was created (default current time)
- `due_at`: Optional datetime for when the task is due (default None)
- `priority`: Priority level of the task (one of "high", "medium", "low"; default "medium")
- `tags`: List of string tags associated with the task (default empty list)

### Relationships
- No direct relationships with other entities; all data is contained within the Task object

### Validation Rules
- `due_at`: Must be a valid datetime object or None
- `priority`: Must be one of "high", "medium", or "low" (case-insensitive, normalized to lowercase)
- `tags`: List of non-empty strings with duplicates removed
- `title`: Must be a non-empty string

### State Transitions
- `completed`: Can transition from False to True (and vice versa) via toggle completion
- `due_at`: Can be set to a datetime value or None
- `priority`: Can be changed between "high", "medium", and "low"
- `tags`: Can have items added or removed

## Storage Entity

### InMemoryTodoStore
The InMemoryTodoStore extends the Phase I implementation with new methods to support Phase II features.

### Methods
- `add_task(title: str, description: str = "", due_at: Optional[datetime] = None, priority: str = "medium", tags: list[str] = []) -> Task`: Add a new task with optional Phase II fields
- `set_due_date(task_id: int, due_date: Union[datetime, str]) -> bool`: Set or update the due date for a task
- `set_priority(task_id: int, priority: str) -> bool`: Set the priority for a task
- `add_tag(task_id: int, tag: str) -> bool`: Add a tag to a task
- `remove_tag(task_id: int, tag: str) -> bool`: Remove a tag from a task
- `search_tasks(keyword: str) -> list[Task]`: Find tasks containing the keyword in title or description
- `filter_tasks(status: Optional[bool] = None, priority: Optional[str] = None, tag: Optional[str] = None, due_condition: Optional[str] = None) -> list[Task]`: Filter tasks by various criteria
- `sort_tasks(criteria: str, reverse: bool = False) -> list[Task]`: Sort tasks by specified criteria
- `get_sorted_tasks() -> list[Task]`: Get the currently sorted list of tasks

### Internal State
- `_tasks`: Dictionary mapping task IDs to Task objects
- `_next_id`: Integer counter for generating unique task IDs
- `_current_sort`: Tuple storing the current sort criteria and direction