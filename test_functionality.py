#!/usr/bin/env python3
"""Test basic functionality to ensure no regression"""

from src.todo_manager import TodoManager

def test_basic_functionality():
    """Test all basic functionality"""
    print('Testing basic functionality...')
    
    # Create a TodoManager instance
    tm = TodoManager()
    
    # Add a task (basic functionality)
    task1 = tm.add_task('Basic Task', 'Basic Description')
    print(f'Added basic task: {task1.title if task1 else "Failed"}')
    
    # List tasks (basic functionality)
    tasks = tm.list_tasks()
    print(f'Total tasks: {len(tasks)}')
    
    # Get task by ID (basic functionality)
    retrieved_task = tm.get_task_by_id(1)
    print(f'Retrieved task ID 1: {retrieved_task.title if retrieved_task else "Not found"}')
    
    # Update task (basic functionality)
    success = tm.update_task(1, 'Updated Basic Task', 'Updated Description')
    print(f'Update task success: {success}')
    
    # Toggle completion (basic functionality)
    completion_success = tm.toggle_completion(1)
    print(f'Toggle completion success: {completion_success}')
    
    # Delete task (basic functionality)
    deleted = tm.delete_task(1)
    print(f'Delete task success: {deleted}')
    
    # Verify deletion
    remaining_tasks = tm.list_tasks()
    print(f'Tasks after deletion: {len(remaining_tasks)}')
    
    print('Basic functionality test completed.')
    
    # Test new functionality
    print('\nTesting new functionality...')
    
    # Add tasks with priority and tags
    task1 = tm.add_task('High Priority Task', 'Important task', 'high', ['work', 'urgent'])
    task2 = tm.add_task('Low Priority Task', 'Less important', 'low', ['personal'])
    task3 = tm.add_task('Medium Priority Task', 'Regular task', 'medium', ['work'])
    
    print(f'Added {len(tm.list_tasks())} tasks with priority and tags')
    
    # Test search
    results = tm.search_by_keyword('important')
    print(f'Search results for \"important\": {len(results)} tasks')
    
    # Test filter by priority
    high_tasks = tm.filter_by_priority('high')
    print(f'High priority tasks: {len(high_tasks)}')
    
    # Test sort by priority
    sorted_tasks = tm.sort_by_criteria('priority')
    print(f'Sorted tasks by priority: {len(sorted_tasks)}')
    
    print('New functionality test completed.')

if __name__ == '__main__':
    test_basic_functionality()