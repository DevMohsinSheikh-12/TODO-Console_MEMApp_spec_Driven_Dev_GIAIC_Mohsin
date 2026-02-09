"""Module implementing the command-line interface for the Todo application."""

import shlex
from typing import List, Tuple, Optional
from .storage import PersistentTodoStore
from .task import Task
from .utils.date_parser import parse_date


class TodoCLI:
    """Command-line interface for the Todo application.

    This class handles command parsing and execution in a REPL loop.
    """

    def __init__(self, data_file: str = "todo_data.json") -> None:
        """Initialize the CLI with a storage instance."""
        self.store = PersistentTodoStore(data_file=data_file)
        self.running = True

    def run(self) -> None:
        """Start the REPL loop for the CLI."""
        print("Welcome to Todo Evolution - Phase III: File Persistence & Advanced Features")
        print("Type 'help' for usage instructions or 'quit' to exit.")

        while self.running:
            try:
                # Check for reminders before each command prompt
                self._check_and_display_reminders()
                
                command_input = input("\ntodo> ").strip()
                if not command_input:
                    continue

                self.process_command(command_input)
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break

    def _check_and_display_reminders(self) -> None:
        """Check for tasks that need reminders and display them."""
        reminder_tasks = self.store.check_for_reminders()
        
        if reminder_tasks:
            print("\n🔔 REMINDERS:")
            for task in reminder_tasks:
                print(f"  • Task #{task.id}: {task.title} is due!")
            print()

    def process_command(self, command_input: str) -> None:
        """Parse and execute a command from user input.

        Args:
            command_input: The raw command string from user input
        """
        try:
            # Split the command using shlex to handle quoted arguments properly
            parts = shlex.split(command_input)
            command = parts[0].lower() if parts else ""

            if command in ["quit", "exit", "q"]:
                self.handle_quit()
            elif command in ["help", "?"]:
                self.handle_help()
            elif command == "add":
                self.handle_add(parts[1:])
            elif command in ["list", "ls", "view"]:
                self.handle_list()
            elif command == "update":
                self.handle_update(parts[1:])
            elif command in ["delete", "del", "remove"]:
                self.handle_delete(parts[1:])
            elif command in ["complete", "done", "toggle"]:
                self.handle_toggle(parts[1:])
            elif command == "search":
                self.handle_search(parts[1:])
            elif command == "filter":
                self.handle_filter(parts[1:])
            elif command == "sort":
                self.handle_sort(parts[1:])
            elif command == "setrecur":
                self.handle_set_recur(parts[1:])
            else:
                print(f"Unknown command: {command}. Type 'help' for usage instructions.")
        except Exception as e:
            print(f"Error processing command: {str(e)}")

    def handle_set_recur(self, args: List[str]) -> None:
        """Handle the setrecur command to set recurrence for a task.

        Args:
            args: Arguments for the setrecur command [id, recurrence pattern]
        """
        if len(args) != 2:
            print("Usage: setrecur <id> <recurrence_pattern>")
            print("Recurrence patterns: DAILY, WEEKLY, MONTHLY, EVERY X DAYS/WEEKS/MONTHS")
            return

        try:
            task_id = int(args[0])
        except ValueError:
            print("Task ID must be a number")
            return

        recurrence_pattern = args[1]

        # Check if task exists
        task = self.store.get_task_by_id(task_id)
        if not task:
            print(f"No task with ID {task_id}")
            return

        # Update the task's recurrence
        task.recurrence = recurrence_pattern
        self.store.save_to_file()  # Save the updated task
        print(f"Set recurrence pattern '{recurrence_pattern}' for task #{task_id}")

    def handle_add(self, args: List[str]) -> None:
        """Handle the add command to create a new task with optional due date, priority, tags, and recurrence.

        Args:
            args: Arguments for the add command [title, description, and optional parameters]
        """
        if len(args) < 1:
            print("Title is required when adding. Usage: add \"title\" [\"description\"] [due \"date\"] [priority level] [tag label1 label2...] [recur pattern]")
            return

        title = args[0]
        description = ""
        due_at: Optional[str] = None
        priority = "medium"
        tags = []
        recurrence = None

        # Process arguments looking for optional parameters
        i = 1
        while i < len(args):
            arg = args[i].lower()

            if arg == "due" and i + 1 < len(args):
                due_at = args[i + 1]
                i += 2
            elif arg == "priority" and i + 1 < len(args):
                priority = args[i + 1]
                i += 2
            elif arg == "recur" and i + 1 < len(args):
                recurrence = args[i + 1]
                i += 2
            elif arg == "tag" and i + 1 < len(args):
                # Collect all following arguments until we hit another known parameter
                j = i + 1
                while j < len(args) and args[j] not in ["due", "priority", "recur"]:
                    tags.append(args[j])
                    j += 1
                i = j
            elif i == 1:  # Second argument could be description
                description = args[i]
                i += 1
            else:
                i += 1

        # Parse the due date if provided
        parsed_due_date = None
        if due_at:
            parsed_due_date = parse_date(due_at)
            if parsed_due_date is None:
                print(f"Invalid date format: {due_at}. Please use YYYY-MM-DD or natural language like 'tomorrow'")
                return

        task = self.store.add_task(title, description, parsed_due_date, priority, tags, recurrence)
        print(f"Added task #{task.id}: {task.title}")

    def handle_list(self) -> None:
        """Handle the list command to display all tasks with enhanced information."""
        tasks = self.store.list_tasks()

        if not tasks:
            print("No tasks found")
            return

        # Print header with new columns
        print(f"{'ID':<3} {'Status':<6} {'Title':<15} {'Due':<10} {'Prio':<4} {'Tags':<15} {'Description':<20}")
        print("-" * 85)

        # Print each task
        for task in tasks:
            status = "✓" if task.completed else "○"
            title = task.title[:13] + ".." if len(task.title) > 13 else task.title
            due_str = task.due_at.strftime('%Y-%m-%d') if task.due_at else ""
            tags_str = ",".join(task.tags[:3])  # Limit to first 3 tags for display
            desc = task.description[:18] + ".." if len(task.description) > 18 else task.description

            print(f"{task.id:<3} {status:<6} {title:<15} {due_str:<10} {task.priority:<4} {tags_str:<15} {desc:<20}")

    def handle_update(self, args: List[str]) -> None:
        """Handle the update command to modify an existing task with new Phase II features.

        Args:
            args: Arguments for the update command [id, field, value, ...]
        """
        if len(args) < 3:
            print("Usage: update <id> [title \"new title\"] [desc \"new description\"] [due \"date\"] [priority level] [addtag label] [deltag label]")
            print("Example: update 1 title \"New title\" due \"tomorrow\" priority high addtag urgent")
            return

        try:
            task_id = int(args[0])
        except ValueError:
            print("Task ID must be a number")
            return

        # Process field-value pairs
        i = 1
        title = None
        description = None
        due_date = None
        priority = None
        add_tags = []
        del_tags = []

        while i < len(args):
            field = args[i].lower()
            if i + 1 >= len(args):
                print(f"No value provided for field '{field}'")
                return

            value = args[i + 1]

            if field == "title":
                title = value
            elif field in ["desc", "description"]:
                description = value
            elif field == "due":
                due_date = parse_date(value)
                if due_date is None:
                    print(f"Invalid date format: {value}. Please use YYYY-MM-DD or natural language like 'tomorrow'")
                    return
            elif field == "priority":
                if value.lower() not in ["high", "medium", "low"]:
                    print(f"Invalid priority: {value}. Use 'high', 'medium', or 'low'")
                    return
                priority = value
            elif field == "addtag":
                add_tags.append(value)
            elif field == "deltag":
                del_tags.append(value)
            else:
                print(f"Unknown field: {field}. Valid fields: title, desc, description, due, priority, addtag, deltag")
                return

            i += 2

        # Update basic fields
        success = self.store.update_task(task_id, title, description)
        if not success:
            print(f"No task with ID {task_id}")
            return

        # Update due date if provided
        if due_date is not None:
            self.store.set_due_date(task_id, due_date)

        # Update priority if provided
        if priority is not None:
            if not self.store.set_priority(task_id, priority):
                print(f"Failed to set priority: {priority}")

        # Add tags if provided
        for tag in add_tags:
            if not self.store.add_tag(task_id, tag):
                print(f"Failed to add tag: {tag}")

        # Remove tags if provided
        for tag in del_tags:
            if not self.store.remove_tag(task_id, tag):
                print(f"Failed to remove tag: {tag}")

        print(f"Updated task #{task_id}")

    def handle_delete(self, args: List[str]) -> None:
        """Handle the delete command to remove a task.

        Args:
            args: Arguments for the delete command [id]
        """
        if len(args) != 1:
            print("Usage: delete <id>")
            return

        try:
            task_id = int(args[0])
        except ValueError:
            print("Task ID must be a number")
            return

        if self.store.delete_task(task_id):
            print(f"Deleted task #{task_id}")
        else:
            print(f"No task with ID {task_id}")

    def handle_toggle(self, args: List[str]) -> None:
        """Handle the toggle command to change task completion status.

        Args:
            args: Arguments for the toggle command [id]
        """
        if len(args) != 1:
            print("Usage: complete <id>")
            return

        try:
            task_id = int(args[0])
        except ValueError:
            print("Task ID must be a number")
            return

        if self.store.toggle_task_completion(task_id):
            task = self.store.get_task_by_id(task_id)
            status = "completed" if task.completed else "marked as pending"
            print(f"Task #{task_id} {status}")
        else:
            print(f"No task with ID {task_id}")

    def handle_search(self, args: List[str]) -> None:
        """Handle the search command to find tasks by keyword.

        Args:
            args: Arguments for the search command [keyword]
        """
        if len(args) != 1:
            print("Usage: search <keyword>")
            return

        keyword = args[0]
        tasks = self.store.search_tasks(keyword)

        if not tasks:
            print(f"No tasks found containing '{keyword}'")
            return

        # Print header with new columns
        print(f"{'ID':<3} {'Status':<6} {'Title':<15} {'Due':<10} {'Prio':<4} {'Tags':<15} {'Description':<20}")
        print("-" * 85)

        # Print each task
        for task in tasks:
            status = "✓" if task.completed else "○"
            title = task.title[:13] + ".." if len(task.title) > 13 else task.title
            due_str = task.due_at.strftime('%Y-%m-%d') if task.due_at else ""
            tags_str = ",".join(task.tags[:3])  # Limit to first 3 tags for display
            desc = task.description[:18] + ".." if len(task.description) > 18 else task.description

            print(f"{task.id:<3} {status:<6} {title:<15} {due_str:<10} {task.priority:<4} {tags_str:<15} {desc:<20}")

    def handle_filter(self, args: List[str]) -> None:
        """Handle the filter command to filter tasks by various criteria.

        Args:
            args: Arguments for the filter command [criteria]
        """
        if len(args) == 0:
            print("Usage: filter [status:done|pending] [priority:high|medium|low] [tag:label] [due:today|overdue|this-week|after:date|before:date]")
            return

        # Parse filter arguments
        status_filter = None
        priority_filter = None
        tag_filter = None
        due_filter = None

        for arg in args:
            if arg.startswith("status:"):
                status_val = arg.split(":")[1].lower()
                if status_val in ["done", "completed"]:
                    status_filter = True
                elif status_val in ["pending", "incomplete"]:
                    status_filter = False
                else:
                    print(f"Invalid status filter: {arg}. Use status:done or status:pending")
                    return
            elif arg.startswith("priority:"):
                priority_val = arg.split(":")[1].lower()
                if priority_val in ["high", "medium", "low"]:
                    priority_filter = priority_val
                else:
                    print(f"Invalid priority filter: {arg}. Use priority:high, priority:medium, or priority:low")
                    return
            elif arg.startswith("tag:"):
                tag_filter = arg.split(":")[1]
            elif arg.startswith("due:"):
                due_filter = arg.split(":")[1]
            else:
                print(f"Unknown filter: {arg}. Use format filter [status:done|pending] [priority:high|medium|low] [tag:label] [due:today|overdue|this-week]")
                return

        tasks = self.store.filter_tasks(status=status_filter, priority=priority_filter,
                                        tag=tag_filter, due_condition=due_filter)

        if not tasks:
            print("No tasks match the filter criteria")
            return

        # Print header with new columns
        print(f"{'ID':<3} {'Status':<6} {'Title':<15} {'Due':<10} {'Prio':<4} {'Tags':<15} {'Description':<20}")
        print("-" * 85)

        # Print each task
        for task in tasks:
            status = "✓" if task.completed else "○"
            title = task.title[:13] + ".." if len(task.title) > 13 else task.title
            due_str = task.due_at.strftime('%Y-%m-%d') if task.due_at else ""
            tags_str = ",".join(task.tags[:3])  # Limit to first 3 tags for display
            desc = task.description[:18] + ".." if len(task.description) > 18 else task.description

            print(f"{task.id:<3} {status:<6} {title:<15} {due_str:<10} {task.priority:<4} {tags_str:<15} {desc:<20}")

    def handle_sort(self, args: List[str]) -> None:
        """Handle the sort command to sort tasks by various criteria.

        Args:
            args: Arguments for the sort command [criteria] [reverse|desc]
        """
        if len(args) == 0:
            print("Usage: sort <criteria> [reverse|desc]")
            print("Criteria: created, due, priority, title")
            return

        criteria = args[0].lower()
        if criteria not in ["created", "due", "priority", "title"]:
            print(f"Invalid sort criteria: {criteria}. Use created, due, priority, or title")
            return

        reverse = False
        if len(args) > 1:
            if args[1].lower() in ["reverse", "desc"]:
                reverse = True
            else:
                print(f"Invalid sort modifier: {args[1]}. Use reverse or desc")
                return

        self.store.set_current_sort(criteria, reverse)
        print(f"Tasks sorted by {criteria}{' (reversed)' if reverse else ''}")

    def handle_quit(self) -> None:
        """Handle the quit command to exit the application."""
        print("Goodbye!")
        self.running = False

    def handle_help(self) -> None:
        """Handle the help command to display usage instructions."""
        print("\nTodo Evolution - Available Commands:")
        print("  add \"title\" [\"description\"] [due \"date\"] [priority level] [tag label...] [recur pattern] - Add a new task")
        print("  list / ls / view                - List all tasks with due date, priority, tags")
        print("  update <id> [title \"new title\"] [desc \"new description\"] [due \"date\"] [priority level] [addtag label] [deltag label] - Update task")
        print("  delete <id> / del <id> / remove <id> - Delete task")
        print("  complete <id> / done <id> / toggle <id> - Toggle completion status")
        print("  search <keyword>                - Search tasks by keyword in title/description")
        print("  filter [status:done|pending] [priority:high|medium|low] [tag:label] [due:today|overdue|this-week] - Filter tasks")
        print("  sort <criteria> [reverse|desc]  - Sort tasks by criteria (created, due, priority, title)")
        print("  setrecur <id> <pattern>         - Set recurrence pattern for a task")
        print("  help                            - Show this help message")
        print("  quit / exit / q                 - Exit the application")
        print("\nExamples:")
        print('  add "Submit report" due 2025-12-31 priority high tag work urgent recur WEEKLY')
        print('  update 1 due "tomorrow" priority low addtag personal')
        print('  search "meeting"')
        print('  filter status:pending priority:high')
        print('  sort due desc')
        print("  setrecur 1 DAILY")
        print("  delete 3")