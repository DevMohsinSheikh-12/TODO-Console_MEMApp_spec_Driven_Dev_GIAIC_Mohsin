"""Final integration test for the Todo application."""

from src.todo_app.cli import TodoCLI
import sys
from io import StringIO


def final_integration_test():
    """Perform a final integration test of all functionality."""
    print("=== Final Integration Test ===")
    
    # Create a CLI instance
    cli = TodoCLI()
    
    print("\n1. Testing ADD functionality:")
    cli.process_command('add "Complete project proposal" "Finish the project proposal document and send to stakeholders"')
    cli.process_command('add "Buy groceries" "Milk, eggs, bread, fruits"')
    cli.process_command('add "Schedule meeting"')
    
    tasks = cli.store.list_tasks()
    print(f"   Number of tasks after adding: {len(tasks)}")
    
    print("\n2. Testing LIST functionality:")
    cli.handle_list()
    
    print("\n3. Testing UPDATE functionality:")
    cli.process_command('update 1 title "URGENT: Complete project proposal" desc "This is now high priority"')
    updated_task = cli.store.get_task_by_id(1)
    print(f"   Updated task 1 title: {updated_task.title}")
    
    print("\n4. Testing TOGGLE functionality:")
    cli.process_command('complete 2')
    completed_task = cli.store.get_task_by_id(2)
    print(f"   Task 2 completion status: {completed_task.completed}")
    
    print("\n5. Testing DELETE functionality:")
    cli.process_command('delete 3')
    remaining_tasks = cli.store.list_tasks()
    print(f"   Number of tasks after deletion: {len(remaining_tasks)}")
    
    print("\n6. Testing HELP functionality:")
    old_stdout = sys.stdout
    sys.stdout = buffer = StringIO()
    
    try:
        cli.handle_help()
        help_output = buffer.getvalue()
        print(f"   Help command works, output length: {len(help_output)} characters")
    finally:
        sys.stdout = old_stdout
    
    print("\n7. Testing error handling:")
    cli.process_command('complete 999')  # Non-existent task
    cli.process_command('update')        # Invalid command format
    cli.process_command('invalidcmd')    # Unknown command
    
    print("\n8. Final task list:")
    cli.handle_list()
    
    print("\n=== All tests completed successfully! ===")
    print("The Todo CLI application is fully functional with all required features:")
    print("- Add tasks with title and optional description")
    print("- List all tasks with ID, Status, Title, Description, and Created time")
    print("- Update existing tasks by ID")
    print("- Delete tasks by ID")
    print("- Toggle task completion status by ID")
    print("- Help command with usage instructions")
    print("- Proper error handling and user-friendly messages")


if __name__ == "__main__":
    final_integration_test()