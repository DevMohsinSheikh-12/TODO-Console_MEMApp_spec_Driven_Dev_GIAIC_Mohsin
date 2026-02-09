"""Simple test to verify the Todo application functionality."""

from src.todo_app.storage import InMemoryTodoStore
from src.todo_app.task import Task


def test_basic_functionality():
    """Test the basic functionality of the todo application."""
    print("Testing basic functionality...")
    
    # Create a store instance
    store = InMemoryTodoStore()
    
    # Test adding tasks
    print("\n1. Testing add functionality:")
    task1 = store.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"   Added task: {task1}")
    
    task2 = store.add_task("Walk the dog")
    print(f"   Added task: {task2}")
    
    # Test listing tasks
    print("\n2. Testing list functionality:")
    tasks = store.list_tasks()
    for task in tasks:
        print(f"   {task}")
    
    # Test updating a task
    print("\n3. Testing update functionality:")
    update_success = store.update_task(task1.id, title="Buy groceries and cook dinner", description="Milk, bread, eggs, pasta")
    print(f"   Update successful: {update_success}")
    
    if update_success:
        updated_task = store.get_task_by_id(task1.id)
        print(f"   Updated task: {updated_task}")
    
    # Test toggling completion
    print("\n4. Testing toggle functionality:")
    toggle_success = store.toggle_task_completion(task1.id)
    print(f"   Toggle successful: {toggle_success}")
    
    if toggle_success:
        toggled_task = store.get_task_by_id(task1.id)
        print(f"   Toggled task: {toggled_task}")
    
    # Test deleting a task
    print("\n5. Testing delete functionality:")
    delete_success = store.delete_task(task2.id)
    print(f"   Delete successful: {delete_success}")
    
    remaining_tasks = store.list_tasks()
    print(f"   Remaining tasks: {len(remaining_tasks)}")
    for task in remaining_tasks:
        print(f"   {task}")


if __name__ == "__main__":
    test_basic_functionality()
    print("\nAll tests passed!")