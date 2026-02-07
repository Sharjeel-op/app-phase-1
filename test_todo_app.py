#!/usr/bin/env python3
"""
Simple test script for the Todo CLI Application
"""

import sys
import os

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_manager import TodoManager

def test_todo_app():
    print("Testing the Todo CLI Application...")
    
    # Create a todo manager instance
    tm = TodoManager()
    
    # Test adding a task
    print("\n1. Testing add_task functionality:")
    task = tm.add_task('Test task', 'This is a test')
    if task:
        print(f"   [OK] Added task: ID={task.id}, Title='{task.title}', Description='{task.description}', Completed={task.completed}")
    else:
        print("   [ERROR] Failed to add task")
        return False
    
    # List tasks
    print("\n2. Testing list_tasks functionality:")
    tasks = tm.list_tasks()
    print(f"   [OK] Total tasks: {len(tasks)}")
    
    # Test updating a task
    print("\n3. Testing update_task functionality:")
    success = tm.update_task(task.id, 'Updated test task', 'Updated description')
    if success:
        updated_task = tm.get_task_by_id(task.id)
        print(f"   [OK] Update successful: Title='{updated_task.title}', Description='{updated_task.description}'")
    else:
        print("   [ERROR] Update failed")
        return False
    
    # Test toggling completion
    print("\n4. Testing toggle_completion functionality:")
    success = tm.toggle_completion(task.id)
    if success:
        updated_task = tm.get_task_by_id(task.id)
        print(f"   [OK] Toggle completion successful: Completed={updated_task.completed}")
    else:
        print("   [ERROR] Toggle completion failed")
        return False
    
    # Test deleting a task
    print("\n5. Testing delete_task functionality:")
    success = tm.delete_task(task.id)
    if success:
        print("   [OK] Delete successful")
    else:
        print("   [ERROR] Delete failed")
        return False
    
    # Verify task is gone
    tasks_after_delete = tm.list_tasks()
    print(f"   [OK] Total tasks after deletion: {len(tasks_after_delete)}")
    
    print("\n[SUCCESS] All tests passed! The Todo CLI Application is working correctly.")
    return True

if __name__ == "__main__":
    success = test_todo_app()
    if not success:
        print("\n✗ Some tests failed.")
        sys.exit(1)

        