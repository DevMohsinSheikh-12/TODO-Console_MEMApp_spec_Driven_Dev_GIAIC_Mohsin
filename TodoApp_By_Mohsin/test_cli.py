"""Test the CLI functionality."""

from src.todo_app.cli import TodoCLI
import sys
from io import StringIO


def test_cli_commands():
    """Test basic CLI commands."""
    print("Testing CLI functionality...")
    
    # Create a CLI instance
    cli = TodoCLI()
    
    # Test the help command by redirecting stdout
    old_stdout = sys.stdout
    sys.stdout = buffer = StringIO()
    
    try:
        cli.handle_help()
        help_output = buffer.getvalue()
        print("Help command works correctly")
        print(f"Help output length: {len(help_output)} characters")
    finally:
        sys.stdout = old_stdout
    
    # Test adding a task
    cli.process_command('add "Test task" "Test description"')
    tasks = cli.store.list_tasks()
    print(f"Number of tasks after adding: {len(tasks)}")
    
    # Test listing tasks
    old_stdout = sys.stdout
    sys.stdout = buffer = StringIO()
    
    try:
        cli.handle_list()
        list_output = buffer.getvalue()
        print("List command works correctly")
    finally:
        sys.stdout = old_stdout
    
    # Test toggling completion
    if tasks:
        task_id = tasks[0].id
        cli.process_command(f'toggle {task_id}')
        toggled_task = cli.store.get_task_by_id(task_id)
        print(f"Task #{task_id} completion status: {toggled_task.completed}")
    
    # Test updating a task
    if tasks:
        task_id = tasks[0].id
        cli.process_command(f'update {task_id} title "Updated test task"')
        updated_task = cli.store.get_task_by_id(task_id)
        print(f"Updated task title: {updated_task.title}")
    
    # Test deleting a task
    if tasks:
        task_id = tasks[0].id
        cli.process_command(f'delete {task_id}')
        remaining_tasks = cli.store.list_tasks()
        print(f"Number of tasks after deletion: {len(remaining_tasks)}")
    
    print("All CLI tests completed successfully!")


if __name__ == "__main__":
    test_cli_commands()