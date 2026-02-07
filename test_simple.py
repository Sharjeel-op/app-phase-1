#!/usr/bin/env python3
"""Simple test to debug the issue"""

from src.task import Task

print("Creating task...")
task = Task(1, 'Test Task', 'Test Description', False, 'high', ['work', 'urgent'])
print("Task created successfully")
print("Task string representation:", repr(str(task)))
print("Task priority:", task.priority)
print("Task tags:", task.tags)

# Test the color function
print("Priority color:", repr(task.get_priority_color()))