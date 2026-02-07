#!/usr/bin/env python3
"""Test to verify all acceptance criteria from the spec are met"""

from src.todo_manager import TodoManager

def test_acceptance_criteria():
    """Test all acceptance criteria from the spec"""
    print('Testing acceptance criteria from the spec...')
    
    # Create a TodoManager instance
    tm = TodoManager()
    
    # 1. Add task → can set priority and tags → visible in list
    print('\n1. Testing: Add task → can set priority and tags → visible in list')
    task = tm.add_task('Meeting Prep', 'Prepare for team meeting', 'high', ['work', 'meeting'])
    print(f'   Add task with priority and tags: {"SUCCESS" if task.priority == "high" and "work" in task.tags else "FAILED"}')
    
    # Verify in list
    tasks = tm.list_tasks()
    task_in_list = tasks[0] if tasks else None
    print(f'   Task visible in list with priority and tags: {"SUCCESS" if task_in_list and task_in_list.priority == "high" and "work" in task_in_list.tags else "FAILED"}')
    
    # 2. List → shows priority and tags for each task
    print('\n2. Testing: List → shows priority and tags for each task')
    print(f'   List shows priority and tags: {"SUCCESS" if task_in_list and hasattr(task_in_list, 'priority') and hasattr(task_in_list, 'tags') else "FAILED"}')
    
    # 3. Update task → can change priority/tags
    print('\n3. Testing: Update task → can change priority/tags')
    update_result = tm.update_task(1, None, None, 'low', ['personal', 'later'])
    updated_task = tm.get_task_by_id(1)
    priority_changed = updated_task.priority == 'low' if updated_task else False
    tags_changed = 'personal' in updated_task.tags if updated_task else False
    print(f'   Update task priority and tags: {"SUCCESS" if update_result and priority_changed and tags_changed else "FAILED"}')
    
    # 4. Search "meeting" → shows tasks containing "meeting" in title/desc/tags
    print('\n4. Testing: Search "meeting" → shows tasks containing "meeting" in title/desc/tags')
    # Add another task with 'meeting' in description
    tm.add_task('Another Task', 'Meeting notes to review', 'medium', ['work'])
    
    search_results = tm.search_by_keyword('meeting')
    print(f'   Search finds tasks with "meeting": {"SUCCESS" if len(search_results) >= 1 else "FAILED"}')
    
    # 5. Filter priority high → only high priority tasks shown
    print('\n5. Testing: Filter priority high → only high priority tasks shown')
    # Add a high priority task
    tm.add_task('High Priority Task', 'Critical task', 'high', ['urgent'])
    
    high_priority_tasks = tm.filter_by_priority('high')
    all_high = all(task.priority == 'high' for task in high_priority_tasks)
    print(f'   Filter shows only high priority tasks: {"SUCCESS" if all_high and len(high_priority_tasks) > 0 else "FAILED"}')
    
    # 6. Sort priority → high tasks first
    print('\n6. Testing: Sort priority → high tasks first')
    sorted_tasks = tm.sort_by_criteria('priority')
    # High priority tasks should come first (index 0-2 for priority values high=0, medium=1, low=2)
    high_tasks_first = True
    current_priority_index = -1
    priority_order = {'high': 0, 'medium': 1, 'low': 2}
    
    for task in sorted_tasks:
        task_priority_index = priority_order.get(task.priority, 3)
        if task_priority_index < current_priority_index:
            high_tasks_first = False
            break
        current_priority_index = task_priority_index
    
    print(f'   Sort shows high priority tasks first: {"SUCCESS" if high_tasks_first and len(sorted_tasks) > 0 else "FAILED"}')
    
    # 7. All basic features still work exactly as before (regression-free)
    print('\n7. Testing: All basic features still work exactly as before (regression-free)')
    
    # Test basic CRUD operations
    basic_add = tm.add_task('Basic Task', 'Basic description')
    basic_get = tm.get_task_by_id(basic_add.id) if basic_add else None
    basic_update = tm.update_task(basic_add.id, 'Updated Basic Task', 'Updated description') if basic_add else False
    basic_toggle = tm.toggle_completion(basic_add.id) if basic_add else False
    basic_delete = tm.delete_task(basic_add.id) if basic_add else False
    
    print(f'   Basic CRUD operations work: {"SUCCESS" if basic_add and basic_get and basic_update and basic_toggle and basic_delete else "FAILED"}')
    
    print('\nAll acceptance criteria test completed!')

if __name__ == '__main__':
    test_acceptance_criteria()