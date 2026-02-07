# Specification: In-Memory Todo CLI Application

## Overview
A command-line todo application that stores tasks purely in memory, with no persistence mechanism. The application provides a simple interactive interface for managing tasks with five core functionalities: adding, viewing, updating, deleting, and marking tasks as complete/incomplete.

## Goals & Success Criteria
- Users can manage their tasks efficiently through a command-line interface
- Application responds to user commands within 2 seconds
- 100% of the 5 core features (add, view, update, delete, mark complete) are fully functional
- Users can complete basic task management workflows without errors
- Application handles invalid inputs gracefully without crashing

## User Stories / Use Cases

### US-1: Add New Task
As a user, I want to add a new task with a title and optional description so that I can track my to-dos.

### US-2: View All Tasks
As a user, I want to see a list of all my tasks with their status so that I can understand what I need to do.

### US-3: Update Existing Task
As a user, I want to update the title or description of an existing task so that I can keep my information current.

### US-4: Delete Task
As a user, I want to remove tasks I no longer need so that I can keep my list clean and organized.

### US-5: Mark Task Complete/Incomplete
As a user, I want to mark tasks as complete or incomplete so that I can track my progress.

## Functional Requirements

### FR-1: Add Task
- System shall accept a required title and optional description from the user
- System shall validate that the title is not empty and contains at least one non-whitespace character, prompting the user again if it is
- System shall assign a unique auto-incrementing integer ID to each task
- System shall set the initial completion status to false (pending)
- System shall store the task in memory
- System shall display a confirmation message after adding the task

### FR-2: View/List Tasks
- System shall display all tasks in a formatted list
- Each displayed task shall show ID, title, shortened description (truncated to 50 characters if longer), and status indicator
- If a description is truncated, it shall end with "..." to indicate more content
- Status indicator shall clearly show whether the task is completed ([✓]) or pending ([ ])
- System shall format the output in a clean, readable table-like structure
- If there are no tasks to display, the system shall show an appropriate message indicating the list is empty

### FR-3: Update Task
- System shall accept an ID to identify the task to update
- System shall allow modification of the title and/or description
- System shall retain existing values if not provided in the update
- System shall not allow changing the ID or completion status through this function
- System shall confirm the update was successful

### FR-4: Delete Task
- System shall accept an ID to identify the task to delete
- System shall remove the task completely from memory
- System shall show a confirmation message if the task was deleted
- System shall show an error message if the task was not found

### FR-5: Mark Task Complete/Incomplete
- System shall accept an ID to identify the task to toggle
- System shall switch the completion status from complete to incomplete or vice versa
- System shall display the updated status after toggling
- System shall show an error message if the task ID is not found

### FR-6: Interactive Command Loop
- System shall continuously prompt the user for commands until they choose to quit
- System shall support the following commands (case-insensitive):
  - `add` → prompt for title and description
  - `list` → show all tasks
  - `update <id>` → prompt for new title and description
  - `delete <id>` → remove task
  - `complete <id>` or `done <id>` → toggle completion
  - `help` → show available commands
  - `quit` or `exit` → terminate the application
- System shall use simple string splitting for command parsing
- System shall handle basic errors gracefully (invalid ID, missing fields, etc.)

## Non-Functional Requirements

### NFR-1: Technology Stack
- Application shall be built using Python 3.13 or higher
- No external dependencies beyond what's required by the constitution
- Follow PEP 8 style guide for code formatting

### NFR-2: Code Quality
- Code shall include type hints where appropriate
- Variable and function names shall be meaningful
- Code shall follow modular structure with separate classes for Task, TodoManager, and main console loop
- Code shall adhere to DRY (Don't Repeat Yourself) principle

### NFR-3: Memory Storage
- Application shall store all tasks in memory only (no file, database, or persistent storage)
- Data shall be lost when the program exits
- Use a list of Task objects or dictionary with ID as key for storage

### NFR-4: Usability
- Application shall provide clear prompts and instructions
- Output shall be formatted cleanly for readability
- Error messages shall be user-friendly and informative

## Acceptance Criteria

### AC-1: Add Task Feature
- [ ] User can add a task with just a title
- [ ] User can add a task with both title and description
- [ ] System assigns unique auto-incrementing IDs starting from 1
- [ ] New task appears in the task list with pending status
- [ ] System shows confirmation after adding

### AC-2: View Tasks Feature
- [ ] All tasks are displayed in a formatted list
- [ ] Each task shows ID, title, description (truncated if long), and status
- [ ] Status is clearly indicated as [✓] for completed or [ ] for pending
- [ ] Output is formatted in a clean, readable way

### AC-3: Update Task Feature
- [ ] User can update a task by specifying its ID
- [ ] User can update just the title, just the description, or both
- [ ] Existing values are preserved when not updated
- [ ] ID and completion status cannot be changed through update
- [ ] System confirms successful update

### AC-4: Delete Task Feature
- [ ] User can delete a task by specifying its ID
- [ ] Task is completely removed from the list
- [ ] System shows confirmation when task is deleted
- [ ] System shows error when task ID doesn't exist

### AC-5: Mark Complete/Incomplete Feature
- [ ] User can toggle completion status by specifying task ID
- [ ] Status changes from pending to complete or complete to pending
- [ ] System shows updated status after toggle
- [ ] System shows error when task ID doesn't exist

### AC-6: Command Interface
- [ ] Interactive loop continues until user enters quit/exit
- [ ] All specified commands work (add, list, update <id>, delete <id>, complete <id>/done <id>, help, quit/exit)
- [ ] Commands work case-insensitively
- [ ] System handles invalid inputs gracefully without crashing

### AC-7: Error Handling
- [ ] Invalid task IDs are handled gracefully with appropriate error messages
- [ ] Missing required fields (like empty titles) are handled appropriately
- [ ] Invalid commands are handled with helpful feedback

## Out of Scope
- Persistence mechanisms (file storage, database)
- Authentication or user accounts
- Task priorities or due dates
- Graphical user interface
- Network connectivity or synchronization
- Import/export functionality
- Batch operations
- Recurring tasks
- Task categorization or tagging
- Advanced search/filter capabilities

## Suggested File Structure
```
/src
  /main.py          # Main entry point with interactive loop
  /task.py          # Task class definition
  /todo_manager.py  # TodoManager class with CRUD operations
/specs
  /001-in-memory-todo-cli
    /spec.md        # This specification
    /plan.md        # Technical plan
    /tasks.md       # Implementation tasks
/.specify
  /memory
    /constitution.md # Project constitution
/README.md          # Setup and usage instructions
```

## Assumptions
- Users have basic familiarity with command-line interfaces
- The application will run on systems with Python 3.13+ installed
- Task titles will be reasonably short (under 100 characters) for display purposes
- Descriptions may be longer but will be truncated for display in the list view

## Clarifications

### Session 2026-02-07
- Q: How should the system validate task titles? → A: Titles must contain at least one non-whitespace character (no empty or space-only titles)

## Open Questions
None