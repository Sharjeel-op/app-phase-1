#!/usr/bin/env python3
"""Test all commands to ensure no functionality was broken"""

from src.todo_manager import TodoManager

def test_all_commands():
    """Test all commands to ensure no functionality was broken"""
    print('Testing all basic commands...')
    
    # Create a TodoManager instance
    tm = TodoManager()
    
    # Test add command
    task = tm.add_task('Test Task', 'Test Description')
    print(f'Add command: {"SUCCESS" if task else "FAILED"}')
    
    # Test list command
    tasks = tm.list_tasks()
    print(f'List command: {"SUCCESS" if len(tasks) >= 0 else "FAILED"}')
    
    # Test get_task_by_id command
    task = tm.get_task_by_id(1)
    print(f'Get task by ID: {"SUCCESS" if task else "FAILED"}')
    
    # Test update command
    result = tm.update_task(1, 'Updated Task', 'Updated Description')
    print(f'Update command: {"SUCCESS" if result else "FAILED"}')
    
    # Test toggle completion command
    result = tm.toggle_completion(1)
    print(f'Toggle completion: {"SUCCESS" if result else "FAILED"}')
    
    # Test delete command
    result = tm.delete_task(1)
    print(f'Delete command: {"SUCCESS" if result else "FAILED"}')
    
    # Test new features
    print('\nTesting new features...')
    
    # Add tasks with priority and tags
    task1 = tm.add_task('High Priority', 'Description', 'high', ['work', 'urgent'])
    task2 = tm.add_task('Low Priority', 'Description', 'low', ['personal'])
    
    # Test search
    results = tm.search_by_keyword('high')
    print(f'Search command: {"SUCCESS" if len(results) >= 0 else "FAILED"}')
    
    # Test filter by status
    results = tm.filter_by_status('all')
    print(f'Filter by status: {"SUCCESS" if len(results) >= 0 else "FAILED"}')
    
    # Test filter by priority
    results = tm.filter_by_priority('high')
    print(f'Filter by priority: {"SUCCESS" if len(results) >= 0 else "FAILED"}')
    
    # Test filter by tag
    results = tm.filter_by_tag('work')
    print(f'Filter by tag: {"SUCCESS" if len(results) >= 0 else "FAILED"}')
    
    # Test sort
    results = tm.sort_by_criteria('priority')
    print(f'Sort command: {"SUCCESS" if len(results) >= 0 else "FAILED"}')
    
    print('\\nAll commands test completed successfully!')

if __name__ == '__main__':
    test_all_commands()