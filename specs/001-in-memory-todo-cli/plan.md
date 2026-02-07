# Implementation Plan: In-Memory Todo CLI Application

## Overview

This plan outlines the implementation of a basic in-memory command-line Todo application in Python. The approach follows a modular design with separate classes for data modeling, business logic, and user interface. Estimated effort is 3-4 hours for a complete MVP implementation that satisfies all core requirements.

Key decisions:
- Use a list of Task objects for in-memory storage
- Implement simple string splitting for command parsing
- Follow object-oriented design with separate classes for each concern
- Implement type hints throughout for better code clarity

## Architecture

The application will follow a modular architecture with three main components:

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────────┐
│   main.py       │    │ todo_manager.py  │    │     task.py         │
│                 │    │                  │    │                     │
│ - Console loop  │───▶│ - Task storage   │───▶│ - Task data model   │
│ - Command       │    │ - CRUD ops       │    │ - ID, title, desc,  │
│   parsing       │    │ - Validation     │    │   completed status  │
│ - User prompts  │    │                  │    │                     │
└─────────────────┘    └──────────────────┘    └─────────────────────┘
```

- `Task`: Represents a single todo item with ID, title, description, and completion status
- `TodoManager`: Manages the collection of tasks with methods for CRUD operations
- `main`: Contains the interactive console loop and command parsing logic

## Task Breakdown

### Phase 1: Project Setup and Data Model
1. **Setup project structure**
   - Create `/src` directory
   - Initialize project files as per constitution
   - Set up UV virtual environment
   - Dependencies: None
   - Acceptance: Project structure matches constitution requirements

2. **Implement Task class**
   - Define Task data model with ID, title, description, and completion status
   - Include type hints as per constitution
   - Add string representation for display
   - Dependencies: None
   - Acceptance: Task class properly represents a todo item per spec

### Phase 2: Business Logic Layer
3. **Implement TodoManager class**
   - Initialize with empty task list and ID counter
   - Implement add_task method with validation
   - Implement list_tasks method
   - Dependencies: Task class
   - Acceptance: Can add and list tasks per functional requirements

4. **Add remaining CRUD operations to TodoManager**
   - Implement update_task method
   - Implement delete_task method
   - Implement toggle_completion method
   - Dependencies: Task class, add_task and list_tasks functionality
   - Acceptance: All CRUD operations work per functional requirements

5. **Add validation and error handling**
   - Implement validation for task titles (non-empty, non-whitespace)
   - Implement error handling for invalid IDs
   - Dependencies: All CRUD operations in TodoManager
   - Acceptance: Errors handled gracefully per spec

### Phase 3: User Interface Layer
6. **Implement main console loop**
   - Create main function with interactive loop
   - Implement command parsing (add, list, update, delete, complete, help, quit)
   - Dependencies: TodoManager class
   - Acceptance: Console loop accepts and processes all required commands

7. **Implement command handlers**
   - Add command: prompt for title and description, validate, add to manager
   - List command: retrieve and display all tasks with proper formatting
   - Update command: prompt for ID and new values, update via manager
   - Delete command: prompt for ID, delete via manager
   - Complete command: prompt for ID, toggle via manager
   - Help command: display available commands
   - Dependencies: Console loop, TodoManager operations
   - Acceptance: All commands work per functional requirements

8. **Add proper output formatting**
   - Format task list with ID, title, truncated description, and status indicator
   - Add appropriate success/error messages
   - Dependencies: List tasks functionality
   - Acceptance: Output formatted cleanly per usability requirements

### Phase 4: Testing and Validation
9. **Manual testing of all features**
   - Test add feature with various inputs (valid, empty title, etc.)
   - Test list feature with empty list and populated list
   - Test update feature with valid and invalid IDs
   - Test delete feature with valid and invalid IDs
   - Test complete feature with valid and invalid IDs
   - Dependencies: All functionality implemented
   - Acceptance: All acceptance criteria met per spec

10. **Code quality validation**
    - Verify PEP 8 compliance
    - Verify type hints are present and correct
    - Verify modular design principles followed
    - Dependencies: All implementation completed
    - Acceptance: Code meets constitution requirements

## Implementation Sequence

1. **Setup environment**: Create project structure in `/src` directory
2. **Create Task model**: Implement the Task class with properties and string representation
3. **Build TodoManager**: Implement the business logic layer with all CRUD operations
4. **Add validation**: Implement input validation and error handling
5. **Create main loop**: Implement the interactive console interface
6. **Connect components**: Link the UI to the business logic
7. **Format output**: Implement proper display formatting per spec
8. **Test manually**: Verify all features work as expected
9. **Validate quality**: Ensure code meets constitution standards

## Tools & Workflow

- **UV**: For virtual environment and package management (as per constitution)
- **Spec-Kit Plus**: For tracking development progress and maintaining specs
- **Python 3.13+**: As required by constitution
- **PEP 8**: Code formatting standard as required by constitution
- **Type hints**: Throughout the codebase as required by constitution

After completing this plan, use `/sp.tasks` to break this plan into granular implementation tasks, then `/sp.implement` for coding.

## Testing Approach

Since this is an MVP, we'll focus on manual console testing for each feature:

1. **Add Task Testing**:
   - Add task with just a title
   - Add task with title and description
   - Attempt to add task with empty title (should fail)
   - Attempt to add task with whitespace-only title (should fail)

2. **List Task Testing**:
   - List tasks when none exist (should show appropriate message)
   - List tasks when multiple exist (should show all with proper formatting)
   - Verify descriptions are truncated to 50 characters with "..."

3. **Update Task Testing**:
   - Update existing task with valid ID
   - Attempt to update non-existent task (should show error)
   - Update just title, just description, and both

4. **Delete Task Testing**:
   - Delete existing task with valid ID
   - Attempt to delete non-existent task (should show error)

5. **Complete Task Testing**:
   - Toggle completion status of existing task
   - Attempt to toggle non-existent task (should show error)
   - Verify status actually toggles between complete/incomplete

6. **Command Interface Testing**:
   - Verify all commands work case-insensitively
   - Verify invalid commands show helpful feedback
   - Verify quit/exit commands terminate the application

## Open Items

- None at this time - all clarifications from the specification have been incorporated

## Out of Scope Reminder

- No persistence (file/database storage) - in-memory only as per spec
- No advanced features (due dates, priorities, categories) - basic functionality only
- No GUI - command-line interface only
- No network connectivity - standalone application