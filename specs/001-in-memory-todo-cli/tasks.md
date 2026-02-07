# Implementation Tasks: In-Memory Todo CLI Application

## Feature Overview

This document outlines the implementation tasks for a basic in-memory command-line Todo application in Python. The application provides a simple interactive interface for managing tasks with five core functionalities: adding, viewing, updating, deleting, and marking tasks as complete/incomplete.

## Phase 1: Setup

### Goal
Initialize the project structure and environment according to the constitution requirements.

### Tasks
- [X] T001 Create project structure with /src directory
- [X] T002 Create src/task.py file for Task class definition
- [X] T003 Create src/todo_manager.py file for TodoManager class
- [X] T004 Create src/main.py file for main console loop
- [X] T005 Set up UV virtual environment

## Phase 2: Foundational Components

### Goal
Implement the foundational components that all user stories depend on.

### Tasks
- [X] T006 [P] Implement Task class with ID, title, description, and completion status in src/task.py
- [X] T007 [P] Add type hints to Task class in src/task.py
- [X] T008 [P] Add string representation to Task class in src/task.py
- [X] T009 [P] Implement TodoManager class with task storage in src/todo_manager.py
- [X] T010 [P] Add auto-incrementing ID counter to TodoManager in src/todo_manager.py

## Phase 3: [US1] Add New Task

### Goal
As a user, I want to add a new task with a title and optional description so that I can track my to-dos.

### Independent Test Criteria
- User can add a task with just a title
- User can add a task with both title and description
- System assigns unique auto-incrementing IDs starting from 1
- New task appears in the task list with pending status
- System shows confirmation after adding

### Tasks
- [X] T011 [US1] Implement add_task method in TodoManager with validation in src/todo_manager.py
- [X] T012 [US1] Add title validation (non-empty, non-whitespace) in src/todo_manager.py
- [X] T013 [US1] Implement add command handler in main.py
- [X] T014 [US1] Add user prompts for title and description in main.py
- [X] T015 [US1] Add confirmation message after adding task in main.py

## Phase 4: [US2] View All Tasks

### Goal
As a user, I want to see a list of all my tasks with their status so that I can understand what I need to do.

### Independent Test Criteria
- All tasks are displayed in a formatted list
- Each task shows ID, title, description (truncated if long), and status
- Status is clearly indicated as [✓] for completed or [ ] for pending
- Output is formatted in a clean, readable way

### Tasks
- [X] T016 [US2] Implement list_tasks method in TodoManager in src/todo_manager.py
- [X] T017 [US2] Implement list command handler in main.py
- [X] T018 [US2] Format task display with ID, title, truncated description (50 chars), and status indicator in main.py
- [X] T019 [US2] Add "..." to truncated descriptions in main.py
- [X] T020 [US2] Display appropriate message when no tasks exist in main.py

## Phase 5: [US3] Update Existing Task

### Goal
As a user, I want to update the title or description of an existing task so that I can keep my information current.

### Independent Test Criteria
- User can update a task by specifying its ID
- User can update just the title, just the description, or both
- Existing values are preserved when not updated
- ID and completion status cannot be changed through update
- System confirms successful update

### Tasks
- [X] T021 [US3] Implement update_task method in TodoManager in src/todo_manager.py
- [X] T022 [US3] Ensure update_task preserves existing values if not provided in src/todo_manager.py
- [X] T023 [US3] Prevent changing ID or completion status in update_task in src/todo_manager.py
- [X] T024 [US3] Implement update command handler in main.py
- [X] T025 [US3] Add user prompts for new title and description in main.py
- [X] T026 [US3] Add confirmation message after updating task in main.py

## Phase 6: [US4] Delete Task

### Goal
As a user, I want to remove tasks I no longer need so that I can keep my list clean and organized.

### Independent Test Criteria
- User can delete a task by specifying its ID
- Task is completely removed from the list
- System shows confirmation when task is deleted
- System shows error when task ID doesn't exist

### Tasks
- [X] T027 [US4] Implement delete_task method in TodoManager in src/todo_manager.py
- [X] T028 [US4] Implement delete command handler in main.py
- [X] T029 [US4] Add confirmation message after deleting task in main.py
- [X] T030 [US4] Add error message when task ID is not found in main.py

## Phase 7: [US5] Mark Task Complete/Incomplete

### Goal
As a user, I want to mark tasks as complete or incomplete so that I can track my progress.

### Independent Test Criteria
- User can toggle completion status by specifying task ID
- Status changes from pending to complete or complete to pending
- System shows updated status after toggle
- System shows error when task ID doesn't exist

### Tasks
- [X] T031 [US5] Implement toggle_completion method in TodoManager in src/todo_manager.py
- [X] T032 [US5] Implement complete/done command handler in main.py
- [X] T033 [US5] Add message showing updated status after toggle in main.py
- [X] T034 [US5] Add error message when task ID is not found in main.py

## Phase 8: Command Interface and Error Handling

### Goal
Implement the interactive command loop and comprehensive error handling as specified.

### Tasks
- [X] T035 Implement main console loop with continuous prompting in main.py
- [X] T036 Implement command parsing (add, list, update, delete, complete, help, quit) in main.py
- [X] T037 Make commands case-insensitive in main.py
- [X] T038 Implement help command to show available commands in main.py
- [X] T039 Implement quit/exit commands to terminate application in main.py
- [X] T040 Add error handling for invalid IDs (non-numeric) in main.py
- [X] T041 Add error handling for invalid commands in main.py
- [X] T042 Add error handling for missing command arguments in main.py

## Phase 9: Polish & Cross-Cutting Concerns

### Goal
Finalize the implementation with proper formatting, validation, and documentation.

### Tasks
- [X] T043 Verify all code follows PEP 8 style guide
- [X] T044 Ensure all functions and methods have proper type hints
- [X] T045 Test all features manually according to the test scenarios
- [X] T046 Add docstrings to all classes and methods
- [X] T047 Create README.md with setup and usage instructions
- [X] T048 Verify all acceptance criteria are met

## Dependencies

- US1 (Add Task) must be completed before US3 (Update Task) and US4 (Delete Task) can be fully tested
- Foundational components (Task class, TodoManager) must be completed before any user story can be implemented
- Command interface (Phase 8) depends on all individual command handlers being implemented

## Parallel Execution Opportunities

- T006-T008 (Task class implementation) can be done in parallel with T009-T010 (TodoManager initialization)
- Individual command handlers (US1-US5) can be developed in parallel after foundational components are complete
- Type hints and docstrings can be added in parallel across multiple files

## Implementation Strategy

1. **MVP First**: Implement the minimum viable product with just the Add and List features (US1 and US2)
2. **Incremental Delivery**: Add one user story at a time, testing each before moving to the next
3. **Continuous Validation**: Verify acceptance criteria after each user story implementation
4. **Quality Assurance**: Final validation of all features before completion