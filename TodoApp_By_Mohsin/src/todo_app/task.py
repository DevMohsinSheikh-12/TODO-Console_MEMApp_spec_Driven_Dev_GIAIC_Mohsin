"""Module defining the Task dataclass for the Todo application."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import TYPE_CHECKING, Literal, Optional

if TYPE_CHECKING:
    from typing import Self


@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier for the task (auto-incremented from 1)
        title: Required title of the task
        description: Optional description of the task (default empty string)
        completed: Boolean indicating if the task is completed (default False)
        created_at: Timestamp when the task was created
        due_at: Optional datetime for when the task is due (default None)
        priority: Priority level of the task (one of "high", "medium", "low"; default "medium")
        tags: List of string tags associated with the task (default empty list)
        recurrence: Optional recurrence pattern for the task (e.g. "DAILY", "WEEKLY", "MONTHLY", "EVERY 3 DAYS"; default None)
        last_completed: Optional datetime when the task was last completed (default None)
        reminder_triggered: Boolean indicating if the reminder has been triggered (default False)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    due_at: Optional[datetime] = None
    priority: Literal["high", "medium", "low"] = "medium"
    tags: list[str] = field(default_factory=list)
    recurrence: Optional[str] = None        # e.g. "DAILY", "WEEKLY", "MONTHLY", "EVERY 3 DAYS"
    last_completed: Optional[datetime] = None
    reminder_triggered: bool = False

    def __str__(self) -> str:
        """Return a string representation of the task."""
        status = "Done" if self.completed else "Pending"
        due_str = self.due_at.strftime('%Y-%m-%d') if self.due_at else ""
        tags_str = ",".join(self.tags[:3])  # Limit to first 3 tags for display
        return f"{self.id} | {status} | {self.title} | {due_str} | {self.priority} | {tags_str} | {self.description}"