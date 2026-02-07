# Tasks: Phase II - Intermediate Organization & Usability Features

## Feature Overview

This feature implements intermediate organization features for the existing in-memory Todo CLI application. The key changes include extending the Task model with priority and tags, adding search, filter, and sort capabilities to the TodoManager, and enhancing the console interface to support new commands. The implementation maintains 100% backward compatibility with existing functionality while adding new organizational capabilities.

## Dependencies

- Python 3.13+
- Existing codebase: `src/task.py`, `src/todo_manager.py`, `src/main.py`
- No external dependencies beyond what's already in the project

## Implementation Strategy

The implementation will follow an incremental approach, starting with foundational changes to the Task model, followed by enhancements to the TodoManager, and finally updates to the console interface. Each user story will be implemented as a complete, independently testable increment.

## Phase 1: Setup

- [X] T001 Set up development environment per constitution.md requirements
- [X] T002 Verify existing functionality works before making changes
- [X] T003 Create backup of current codebase before implementing changes

## Phase 2: Foundational Changes

- [X] T004 [P] Update Task model to include priority field with validation in src/task.py
- [X] T005 [P] Update Task model to include tags field as list[str] in src/task.py
- [X] T006 [P] Update Task.__str__ method to include priority and tags display in src/task.py
- [X] T007 [P] Update Task.__init__ method to accept priority and tags parameters in src/task.py

## Phase 3: User Story 1 - Assign Priority to Tasks (Priority: P1)

**Goal**: Enable users to assign priority (high, medium, low) to tasks and display priority in list view.

**Independent Test Criteria**:
- Can add a task with a priority level and verify it's displayed in the list
- Can see priority level for each task (e.g., [HIGH], [MED], [LOW])
- Can update a task's priority and see it reflected in the list

**Tasks**:

- [X] T008 [US1] Implement priority validation in Task model in src/task.py
- [X] T009 [US1] Update TodoManager.list_tasks() to display priority with ANSI colors
- [X] T010 [US1] Add ANSI color constants for priority display in src/todo_manager.py
- [X] T011 [US1] Update add_task flow to prompt for priority selection in src/main.py
- [X] T012 [US1] Update update_task flow to allow changing priority in src/main.py

## Phase 4: User Story 2 - Tag Tasks with Categories (Priority: P1)

**Goal**: Enable users to add multiple tags to tasks and display tags in list view.

**Independent Test Criteria**:
- Can add a task with tags and verify they're displayed in the list
- Can see tags for each task (e.g., #work #urgent)
- Can update a task's tags and see them reflected in the list

**Tasks**:

- [X] T013 [US2] Update TodoManager.list_tasks() to display tags in src/todo_manager.py
- [X] T014 [US2] Format tags display as #tag1 #tag2 in src/todo_manager.py
- [X] T015 [US2] Update add_task flow to collect comma-separated tags in src/main.py
- [X] T016 [US2] Update update_task flow to allow changing tags in src/main.py
- [X] T017 [US2] Implement tag parsing from comma-separated input in src/main.py

## Phase 5: User Story 3 - Search Tasks by Keyword (Priority: P2)

**Goal**: Enable users to search for tasks by keyword in title, description, or tags.

**Independent Test Criteria**:
- Can search for a keyword and see all matching tasks
- Search is case-insensitive
- Shows appropriate message when no matches are found

**Tasks**:

- [X] T018 [US3] Implement TodoManager.search_by_keyword() method in src/todo_manager.py
- [X] T019 [US3] Add search command parsing to main.py command dispatcher
- [X] T020 [US3] Implement case-insensitive search across title, description, and tags
- [X] T021 [US3] Handle case where no matches are found in search results

## Phase 6: User Story 4 - Filter Tasks (Priority: P2)

**Goal**: Enable users to filter tasks by status, priority, or tag.

**Independent Test Criteria**:
- Can filter tasks by status (completed, pending, all)
- Can filter tasks by priority (high, medium, low, all)
- Can filter tasks by specific tag

**Tasks**:

- [X] T022 [US4] Implement TodoManager.filter_by_status() method in src/todo_manager.py
- [X] T023 [US4] Implement TodoManager.filter_by_priority() method in src/todo_manager.py
- [X] T024 [US4] Implement TodoManager.filter_by_tag() method in src/todo_manager.py
- [X] T025 [US4] Add filter command parsing to main.py command dispatcher
- [X] T026 [US4] Implement filter command with sub-options (status/priority/tag) in main.py

## Phase 7: User Story 5 - Sort Tasks (Priority: P3)

**Goal**: Enable users to sort tasks by priority, alphabetical order, or creation date.

**Independent Test Criteria**:
- Can sort tasks by priority (high to low)
- Can sort tasks alphabetically by title
- Can sort tasks by creation date (oldest to newest)

**Tasks**:

- [X] T027 [US5] Implement TodoManager.sort_by_criteria() method in src/todo_manager.py
- [X] T028 [US5] Add sort command parsing to main.py command dispatcher
- [X] T029 [US5] Implement priority sorting logic (high → low) in todo_manager.py
- [X] T030 [US5] Implement alphabetical sorting by title in todo_manager.py
- [X] T031 [US5] Implement creation date sorting (oldest → newest) in todo_manager.py

## Phase 8: Polish & Cross-Cutting Concerns

- [X] T032 Update help text to include new commands and functionality in main.py
- [X] T033 Add error handling for invalid priority values in input validation
- [X] T034 Add error handling for malformed tag inputs in input validation
- [X] T035 Test ANSI color compatibility on different platforms
- [X] T036 Perform regression testing to ensure all basic features still work
- [X] T037 Update README.md with documentation for new features
- [X] T038 Run all basic commands to confirm no functionality was broken
- [X] T039 Verify all acceptance criteria from spec are met
- [X] T040 Conduct final testing of all new functionality

## Parallel Execution Opportunities

- Tasks T004-T007 (foundational Task model changes) can be worked on in parallel
- User stories 1 and 2 (priority and tags) can be developed in parallel after foundational changes
- User stories 3, 4, and 5 (search, filter, sort) can be developed in parallel after Task model updates
- Each user story's implementation can be tested independently before integration