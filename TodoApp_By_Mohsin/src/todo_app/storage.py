"""Module implementing the persistent storage for the Todo application."""

import json
import signal
import atexit
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Union
from .task import Task


class PersistentTodoStore:
    """Handles all data operations for the Todo application with file persistence.

    This class provides CRUD operations for tasks stored in memory and persisted to a JSON file.
    """

    def __init__(self, data_file: str = "todo_data.json") -> None:
        """Initialize the storage with an empty task dictionary and ID counter.
        
        Args:
            data_file: Path to the JSON file for persistence (default: "todo_data.json")
        """
        self.data_file = Path(data_file)
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
        self._current_sort: tuple = ("created", False)  # (criteria, reverse)
        
        # Load existing data if file exists
        self.load_from_file()
        
        # Register cleanup handlers for graceful shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
        atexit.register(self.save_to_file)

    def _signal_handler(self, signum, frame):
        """Handle signals to ensure data is saved before exit."""
        self.save_to_file()
        exit(0)

    def add_task(self, title: str, description: str = "", due_at: Optional[datetime] = None,
                 priority: str = "medium", tags: list[str] = None, 
                 recurrence: Optional[str] = None) -> Task:
        """Add a new task to the store.

        Args:
            title: The required title of the task
            description: The optional description of the task
            due_at: Optional due date for the task
            priority: Priority level ("high", "medium", "low") - defaults to "medium"
            tags: List of tags for the task - defaults to empty list
            recurrence: Optional recurrence pattern for the task (e.g. "DAILY", "WEEKLY", "MONTHLY")

        Returns:
            The newly created Task object
        """
        if tags is None:
            tags = []

        # Validate priority
        priority = priority.lower()
        if priority not in ["high", "medium", "low"]:
            priority = "medium"  # Default to medium if invalid

        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            due_at=due_at,
            priority=priority,
            tags=tags.copy(),  # Create a copy to avoid shared references
            recurrence=recurrence
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        
        # Save to file after adding
        self.save_to_file()
        return task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """Update an existing task's title and/or description.

        Args:
            task_id: The ID of the task to update
            title: The new title (if provided)
            description: The new description (if provided)

        Returns:
            True if the task was updated, False if the task doesn't exist
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
            
        # Save to file after updating
        self.save_to_file()
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if the task doesn't exist
        """
        if task_id not in self._tasks:
            return False

        del self._tasks[task_id]
        
        # Save to file after deleting
        self.save_to_file()
        return True

    def list_tasks(self) -> List[Task]:
        """Retrieve all tasks in the store.

        Returns:
            A list of all Task objects
        """
        tasks = list(self._tasks.values())
        return self.sort_tasks(tasks, self._current_sort[0], self._current_sort[1])

    def toggle_task_completion(self, task_id: int) -> bool:
        """Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if the task status was toggled, False if the task doesn't exist
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]
        old_completed_state = task.completed
        task.completed = not task.completed
        task.last_completed = datetime.now() if task.completed else None

        # Handle recurring tasks
        if task.completed and task.recurrence and not old_completed_state:
            self._create_next_occurrence(task)

        # Save to file after toggling
        self.save_to_file()
        return True

    def _create_next_occurrence(self, task: Task) -> None:
        """Create the next occurrence of a recurring task.

        Args:
            task: The completed recurring task
        """
        if not task.recurrence:
            return

        # Parse recurrence pattern and create next occurrence
        next_due_date = self._calculate_next_due_date(task.due_at, task.recurrence)
        
        # Create a new task with the same properties but reset completion status
        new_task = Task(
            id=self._next_id,
            title=task.title,
            description=task.description,
            completed=False,
            created_at=datetime.now(),
            due_at=next_due_date,
            priority=task.priority,
            tags=task.tags,
            recurrence=task.recurrence,
            last_completed=None,
            reminder_triggered=False
        )
        
        self._tasks[self._next_id] = new_task
        self._next_id += 1

    def _calculate_next_due_date(self, current_due: Optional[datetime], recurrence: str) -> Optional[datetime]:
        """Calculate the next due date based on recurrence pattern.

        Args:
            current_due: The current due date
            recurrence: The recurrence pattern (e.g. "DAILY", "WEEKLY", "MONTHLY", "EVERY 3 DAYS")

        Returns:
            The next due date based on the recurrence pattern
        """
        if not current_due:
            return None

        # Parse the recurrence pattern
        recurrence = recurrence.upper()
        
        if recurrence == "DAILY":
            return current_due + timedelta(days=1)
        elif recurrence == "WEEKLY":
            return current_due + timedelta(weeks=1)
        elif recurrence == "MONTHLY":
            # Add approximately one month (30 days)
            return current_due + timedelta(days=30)
        elif recurrence.startswith("EVERY"):
            # Handle patterns like "EVERY 3 DAYS", "EVERY 2 WEEKS", etc.
            try:
                parts = recurrence.split()
                if len(parts) >= 3 and parts[1].isdigit():
                    number = int(parts[1])
                    unit = parts[2].upper()
                    
                    if "DAY" in unit:
                        return current_due + timedelta(days=number)
                    elif "WEEK" in unit:
                        return current_due + timedelta(weeks=number)
                    elif "MONTH" in unit:
                        # Approximate months as 30 days
                        return current_due + timedelta(days=number * 30)
            except (ValueError, IndexError):
                pass
        
        # If pattern is unrecognized, return the same date
        return current_due

    def check_for_reminders(self) -> List[Task]:
        """Check for tasks that need reminders and return them.

        Returns:
            List of tasks that need to be reminded about
        """
        now = datetime.now()
        reminder_tasks = []

        for task in self._tasks.values():
            # Check if task is not completed, has a due date, and hasn't been reminded yet
            if (not task.completed and 
                task.due_at and 
                not task.reminder_triggered and
                task.due_at <= now):
                
                # Mark as reminded
                task.reminder_triggered = True
                reminder_tasks.append(task)

        # Save to file if any reminders were triggered
        if reminder_tasks:
            self.save_to_file()

        return reminder_tasks

    def set_due_date(self, task_id: int, due_date: Union[datetime, str]) -> bool:
        """Set or update the due date for a task.

        Args:
            task_id: The ID of the task to update
            due_date: The new due date (datetime object or string to parse)

        Returns:
            True if the due date was set, False if the task doesn't exist
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]
        if isinstance(due_date, str):
            # For simplicity, we'll assume the string is already parsed elsewhere
            # In a real implementation, we'd parse the string here
            task.due_at = datetime.fromisoformat(due_date.replace('Z', '+00:00')) if due_date else None
        else:
            task.due_at = due_date
            
        # Save to file after updating
        self.save_to_file()
        return True

    def set_priority(self, task_id: int, priority: str) -> bool:
        """Set the priority for a task.

        Args:
            task_id: The ID of the task to update
            priority: The new priority ("high", "medium", "low")

        Returns:
            True if the priority was set, False if the task doesn't exist
        """
        if task_id not in self._tasks:
            return False

        priority = priority.lower()
        if priority not in ["high", "medium", "low"]:
            return False  # Invalid priority

        task = self._tasks[task_id]
        task.priority = priority
        
        # Save to file after updating
        self.save_to_file()
        return True

    def add_tag(self, task_id: int, tag: str) -> bool:
        """Add a tag to a task.

        Args:
            task_id: The ID of the task to update
            tag: The tag to add

        Returns:
            True if the tag was added, False if the task doesn't exist
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]
        if tag not in task.tags:
            task.tags.append(tag)
            
        # Save to file after updating
        self.save_to_file()
        return True

    def remove_tag(self, task_id: int, tag: str) -> bool:
        """Remove a tag from a task.

        Args:
            task_id: The ID of the task to update
            tag: The tag to remove

        Returns:
            True if the tag was removed, False if the task doesn't exist
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]
        if tag in task.tags:
            task.tags.remove(tag)
            
        # Save to file after updating
        self.save_to_file()
        return True

    def search_tasks(self, keyword: str) -> List[Task]:
        """Find tasks containing the keyword in title or description.

        Args:
            keyword: The keyword to search for (case-insensitive)

        Returns:
            List of tasks containing the keyword
        """
        keyword_lower = keyword.lower()
        matching_tasks = []

        for task in self._tasks.values():
            if (keyword_lower in task.title.lower() or
                keyword_lower in task.description.lower()):
                matching_tasks.append(task)

        return self.sort_tasks(matching_tasks, self._current_sort[0], self._current_sort[1])

    def filter_tasks(self, status: Optional[bool] = None, priority: Optional[str] = None,
                     tag: Optional[str] = None, due_condition: Optional[str] = None) -> List[Task]:
        """Filter tasks by various criteria.

        Args:
            status: Filter by completion status (True for completed, False for pending)
            priority: Filter by priority ("high", "medium", "low")
            tag: Filter by tag (task must contain this tag)
            due_condition: Filter by due date condition ("overdue", "today", "this-week", etc.)

        Returns:
            List of tasks matching all specified criteria
        """
        filtered_tasks = list(self._tasks.values())

        # Apply status filter
        if status is not None:
            filtered_tasks = [task for task in filtered_tasks if task.completed == status]

        # Apply priority filter
        if priority is not None:
            priority = priority.lower()
            filtered_tasks = [task for task in filtered_tasks if task.priority == priority]

        # Apply tag filter
        if tag is not None:
            filtered_tasks = [task for task in filtered_tasks if tag in task.tags]

        # Apply due date filter
        if due_condition is not None:
            now = datetime.now()
            if due_condition == "overdue":
                filtered_tasks = [task for task in filtered_tasks
                                 if task.due_at and task.due_at < now and not task.completed]
            elif due_condition == "today":
                filtered_tasks = [task for task in filtered_tasks
                                 if task.due_at and task.due_at.date() == now.date()]
            elif due_condition == "this-week":
                from datetime import timedelta
                week_start = now.date() - timedelta(days=now.weekday())  # Monday
                week_end = week_start + timedelta(days=6)  # Sunday
                filtered_tasks = [task for task in filtered_tasks
                                 if task.due_at and week_start <= task.due_at.date() <= week_end]

        return self.sort_tasks(filtered_tasks, self._current_sort[0], self._current_sort[1])

    def sort_tasks(self, tasks: List[Task], criteria: str = "created", reverse: bool = False) -> List[Task]:
        """Sort tasks by specified criteria.

        Args:
            tasks: List of tasks to sort
            criteria: Sort criteria ("created", "due", "priority", "title")
            reverse: Whether to reverse the sort order

        Returns:
            Sorted list of tasks
        """
        if criteria == "created":
            sorted_tasks = sorted(tasks, key=lambda t: t.created_at, reverse=reverse)
        elif criteria == "due":
            # Sort by due date, with None values at the end
            sorted_tasks = sorted(tasks,
                                key=lambda t: (t.due_at is None, t.due_at),
                                reverse=reverse)
        elif criteria == "priority":
            # Define priority order: high > medium > low
            priority_order = {"high": 0, "medium": 1, "low": 2}
            sorted_tasks = sorted(tasks,
                                key=lambda t: priority_order.get(t.priority, 1),
                                reverse=reverse)
        elif criteria == "title":
            sorted_tasks = sorted(tasks, key=lambda t: t.title.lower(), reverse=reverse)
        else:
            # Default to created date if invalid criteria
            sorted_tasks = sorted(tasks, key=lambda t: t.created_at, reverse=reverse)

        return sorted_tasks

    def set_current_sort(self, criteria: str, reverse: bool = False) -> None:
        """Set the current sort order for list operations.

        Args:
            criteria: Sort criteria ("created", "due", "priority", "title")
            reverse: Whether to reverse the sort order
        """
        self._current_sort = (criteria, reverse)

    def load_from_file(self) -> bool:
        """Load tasks from the JSON data file.
        
        Returns:
            True if loading was successful, False if file doesn't exist or is corrupted
        """
        if not self.data_file.exists():
            # File doesn't exist, start with empty list
            return False

        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
            # Clear current tasks
            self._tasks.clear()
            
            # Load tasks from JSON
            for task_data in data.get('tasks', []):
                # Convert datetime strings back to datetime objects
                created_at = datetime.fromisoformat(task_data['created_at']) if task_data['created_at'] else None
                due_at = datetime.fromisoformat(task_data['due_at']) if task_data['due_at'] else None
                last_completed = datetime.fromisoformat(task_data['last_completed']) if task_data['last_completed'] else None
                
                task = Task(
                    id=task_data['id'],
                    title=task_data['title'],
                    description=task_data['description'],
                    completed=task_data['completed'],
                    created_at=created_at,
                    due_at=due_at,
                    priority=task_data['priority'],
                    tags=task_data['tags'],
                    recurrence=task_data.get('recurrence'),
                    last_completed=last_completed,
                    reminder_triggered=task_data.get('reminder_triggered', False)
                )
                
                self._tasks[task.id] = task
                
            # Set next ID based on highest existing ID
            if self._tasks:
                self._next_id = max(self._tasks.keys()) + 1
            else:
                self._next_id = 1
                
            return True
        except (json.JSONDecodeError, KeyError, ValueError, TypeError):
            # File is corrupted, start with empty list
            print(f"Warning: Could not load data from {self.data_file}. Starting with empty task list.")
            self._tasks.clear()
            self._next_id = 1
            return False

    def save_to_file(self) -> bool:
        """Save tasks to the JSON data file.
        
        Returns:
            True if saving was successful, False otherwise
        """
        try:
            # Prepare data for JSON serialization
            tasks_data = []
            for task in self._tasks.values():
                task_dict = {
                    'id': task.id,
                    'title': task.title,
                    'description': task.description,
                    'completed': task.completed,
                    'created_at': task.created_at.isoformat() if task.created_at else None,
                    'due_at': task.due_at.isoformat() if task.due_at else None,
                    'priority': task.priority,
                    'tags': task.tags,
                    'recurrence': task.recurrence,
                    'last_completed': task.last_completed.isoformat() if task.last_completed else None,
                    'reminder_triggered': task.reminder_triggered
                }
                tasks_data.append(task_dict)
                
            # Write to file with pretty printing
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump({'tasks': tasks_data}, f, indent=2, ensure_ascii=False)
                
            return True
        except Exception as e:
            print(f"Error saving data to {self.data_file}: {str(e)}")
            return False