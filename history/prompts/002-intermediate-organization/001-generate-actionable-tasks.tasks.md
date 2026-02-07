---
id: "001"
title: "generate-actionable-tasks"
stage: "tasks"
date: "2026-02-08"
model: "Qwen"
feature: "002-intermediate-organization"
branch: "002-intermediate-organization"
user: "user"
command: "/sp.tasks Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts."
labels: ["tasks", "implementation", "planning"]
spec: "D:\\todo\\specs\\002-intermediate-organization\\spec.md"
plan: "D:\\todo\\specs\\002-intermediate-organization\\plan.md"
ticket: null
adr: null
pr: null
files_yaml:
  - "D:\\todo\\specs\\002-intermediate-organization\\tasks.md"
tests_yaml: []
prompt_text: "/sp.tasks Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts."
response_text: "# Tasks: Phase II - Intermediate Organization & Usability Features\n\n## Feature Overview\n\nThis feature implements intermediate organization features for the existing in-memory Todo CLI application. The key changes include extending the Task model with priority and tags, adding search, filter, and sort capabilities to the TodoManager, and enhancing the console interface to support new commands. The implementation maintains 100% backward compatibility with existing functionality while adding new organizational capabilities.\n\n## Dependencies\n\n- Python 3.13+\n- Existing codebase: `src/task.py`, `src/todo_manager.py`, `src/main.py`\n- No external dependencies beyond what's already in the project\n\n## Implementation Strategy\n\nThe implementation will follow an incremental approach, starting with foundational changes to the Task model, followed by enhancements to the TodoManager, and finally updates to the console interface. Each user story will be implemented as a complete, independently testable increment.\n\n## Phase 1: Setup\n\n- [ ] T001 Set up development environment per constitution.md requirements\n- [ ] T002 Verify existing functionality works before making changes\n- [ ] T003 Create backup of current codebase before implementing changes\n\n## Phase 2: Foundational Changes\n\n- [ ] T004 [P] Update Task model to include priority field with validation in src/task.py\n- [ ] T005 [P] Update Task model to include tags field as list[str] in src/task.py\n- [ ] T006 [P] Update Task.__str__ method to include priority and tags display in src/task.py\n- [ ] T007 [P] Update Task.__init__ method to accept priority and tags parameters in src/task.py\n\n## Phase 3: User Story 1 - Assign Priority to Tasks (Priority: P1)\n\n**Goal**: Enable users to assign priority (high, medium, low) to tasks and display priority in list view.\n\n**Independent Test Criteria**:\n- Can add a task with a priority level and verify it's displayed in the list\n- Can see priority level for each task (e.g., [HIGH], [MED], [LOW])\n- Can update a task's priority and see it reflected in the list\n\n**Tasks**:\n\n- [ ] T008 [US1] Implement priority validation in Task model in src/task.py\n- [ ] T009 [US1] Update TodoManager.list_tasks() to display priority with ANSI colors\n- [ ] T010 [US1] Add ANSI color constants for priority display in src/todo_manager.py\n- [ ] T011 [US1] Update add_task flow to prompt for priority selection in src/main.py\n- [ ] T012 [US1] Update update_task flow to allow changing priority in src/main.py\n\n## Phase 4: User Story 2 - Tag Tasks with Categories (Priority: P1)\n\n**Goal**: Enable users to add multiple tags to tasks and display tags in list view.\n\n**Independent Test Criteria**:\n- Can add a task with tags and verify they're displayed in the list\n- Can see tags for each task (e.g., #work #urgent)\n- Can update a task's tags and see them reflected in the list\n\n**Tasks**:\n\n- [ ] T013 [US2] Update TodoManager.list_tasks() to display tags in src/todo_manager.py\n- [ ] T014 [US2] Format tags display as #tag1 #tag2 in src/todo_manager.py\n- [ ] T015 [US2] Update add_task flow to collect comma-separated tags in src/main.py\n- [ ] T016 [US2] Update update_task flow to allow changing tags in src/main.py\n- [ ] T017 [US2] Implement tag parsing from comma-separated input in src/main.py\n\n## Phase 5: User Story 3 - Search Tasks by Keyword (Priority: P2)\n\n**Goal**: Enable users to search for tasks by keyword in title, description, or tags.\n\n**Independent Test Criteria**:\n- Can search for a keyword and see all matching tasks\n- Search is case-insensitive\n- Shows appropriate message when no matches are found\n\n**Tasks**:\n\n- [ ] T018 [US3] Implement TodoManager.search_by_keyword() method in src/todo_manager.py\n- [ ] T019 [US3] Add search command parsing to main.py command dispatcher\n- [ ] T020 [US3] Implement case-insensitive search across title, description, and tags\n- [ ] T021 [US3] Handle case where no matches are found in search results\n\n## Phase 6: User Story 4 - Filter Tasks (Priority: P2)\n\n**Goal**: Enable users to filter tasks by status, priority, or tag.\n\n**Independent Test Criteria**:\n- Can filter tasks by status (completed, pending, all)\n- Can filter tasks by priority (high, medium, low, all)\n- Can filter tasks by specific tag\n\n**Tasks**:\n\n- [ ] T022 [US4] Implement TodoManager.filter_by_status() method in src/todo_manager.py\n- [ ] T023 [US4] Implement TodoManager.filter_by_priority() method in src/todo_manager.py\n- [ ] T024 [US4] Implement TodoManager.filter_by_tag() method in src/todo_manager.py\n- [ ] T025 [US4] Add filter command parsing to main.py command dispatcher\n- [ ] T026 [US4] Implement filter command with sub-options (status/priority/tag) in main.py\n\n## Phase 7: User Story 5 - Sort Tasks (Priority: P3)\n\n**Goal**: Enable users to sort tasks by priority, alphabetical order, or creation date.\n\n**Independent Test Criteria**:\n- Can sort tasks by priority (high to low)\n- Can sort tasks alphabetically by title\n- Can sort tasks by creation date (oldest to newest)\n\n**Tasks**:\n\n- [ ] T027 [US5] Implement TodoManager.sort_by_criteria() method in src/todo_manager.py\n- [ ] T028 [US5] Add sort command parsing to main.py command dispatcher\n- [ ] T029 [US5] Implement priority sorting logic (high → low) in todo_manager.py\n- [ ] T030 [US5] Implement alphabetical sorting by title in todo_manager.py\n- [ ] T031 [US5] Implement creation date sorting (oldest → newest) in todo_manager.py\n\n## Phase 8: Polish & Cross-Cutting Concerns\n\n- [ ] T032 Update help text to include new commands and functionality in main.py\n- [ ] T033 Add error handling for invalid priority values in input validation\n- [ ] T034 Add error handling for malformed tag inputs in input validation\n- [ ] T035 Test ANSI color compatibility on different platforms\n- [ ] T036 Perform regression testing to ensure all basic features still work\n- [ ] T037 Update README.md with documentation for new features\n- [ ] T038 Run all basic commands to confirm no functionality was broken\n- [ ] T039 Verify all acceptance criteria from spec are met\n- [ ] T040 Conduct final testing of all new functionality\n\n## Parallel Execution Opportunities\n\n- Tasks T004-T007 (foundational Task model changes) can be worked on in parallel\n- User stories 1 and 2 (priority and tags) can be developed in parallel after foundational changes\n- User stories 3, 4, and 5 (search, filter, sort) can be developed in parallel after Task model updates\n- Each user story's implementation can be tested independently before integration"
outcome: "Successfully generated an actionable, dependency-ordered tasks.md file for the intermediate organization features. The tasks are organized by user story in priority order, with clear dependencies and independent test criteria for each story. The file includes 40 specific tasks across 8 phases, from setup to final testing."
evaluation: "The generated tasks.md file follows the required format with proper checklist formatting (checkbox, ID, labels, file paths). Tasks are organized by user story in priority order as specified in the feature spec. Each user story has its own phase with clear goals and independent test criteria. The implementation strategy is incremental and follows the plan.md specifications. Parallel execution opportunities are identified to optimize development time."
---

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

- [ ] T001 Set up development environment per constitution.md requirements
- [ ] T002 Verify existing functionality works before making changes
- [ ] T003 Create backup of current codebase before implementing changes

## Phase 2: Foundational Changes

- [ ] T004 [P] Update Task model to include priority field with validation in src/task.py
- [ ] T005 [P] Update Task model to include tags field as list[str] in src/task.py
- [ ] T006 [P] Update Task.__str__ method to include priority and tags display in src/task.py
- [ ] T007 [P] Update Task.__init__ method to accept priority and tags parameters in src/task.py

## Phase 3: User Story 1 - Assign Priority to Tasks (Priority: P1)

**Goal**: Enable users to assign priority (high, medium, low) to tasks and display priority in list view.

**Independent Test Criteria**:
- Can add a task with a priority level and verify it's displayed in the list
- Can see priority level for each task (e.g., [HIGH], [MED], [LOW])
- Can update a task's priority and see it reflected in the list

**Tasks**:

- [ ] T008 [US1] Implement priority validation in Task model in src/task.py
- [ ] T009 [US1] Update TodoManager.list_tasks() to display priority with ANSI colors
- [ ] T010 [US1] Add ANSI color constants for priority display in src/todo_manager.py
- [ ] T011 [US1] Update add_task flow to prompt for priority selection in src/main.py
- [ ] T012 [US1] Update update_task flow to allow changing priority in src/main.py

## Phase 4: User Story 2 - Tag Tasks with Categories (Priority: P1)

**Goal**: Enable users to add multiple tags to tasks and display tags in list view.

**Independent Test Criteria**:
- Can add a task with tags and verify they're displayed in the list
- Can see tags for each task (e.g., #work #urgent)
- Can update a task's tags and see them reflected in the list

**Tasks**:

- [ ] T013 [US2] Update TodoManager.list_tasks() to display tags in src/todo_manager.py
- [ ] T014 [US2] Format tags display as #tag1 #tag2 in src/todo_manager.py
- [ ] T015 [US2] Update add_task flow to collect comma-separated tags in src/main.py
- [ ] T016 [US2] Update update_task flow to allow changing tags in src/main.py
- [ ] T017 [US2] Implement tag parsing from comma-separated input in src/main.py

## Phase 5: User Story 3 - Search Tasks by Keyword (Priority: P2)

**Goal**: Enable users to search for tasks by keyword in title, description, or tags.

**Independent Test Criteria**:
- Can search for a keyword and see all matching tasks
- Search is case-insensitive
- Shows appropriate message when no matches are found

**Tasks**:

- [ ] T018 [US3] Implement TodoManager.search_by_keyword() method in src/todo_manager.py
- [ ] T019 [US3] Add search command parsing to main.py command dispatcher
- [ ] T020 [US3] Implement case-insensitive search across title, description, and tags
- [ ] T021 [US3] Handle case where no matches are found in search results

## Phase 6: User Story 4 - Filter Tasks (Priority: P2)

**Goal**: Enable users to filter tasks by status, priority, or tag.

**Independent Test Criteria**:
- Can filter tasks by status (completed, pending, all)
- Can filter tasks by priority (high, medium, low, all)
- Can filter tasks by specific tag

**Tasks**:

- [ ] T022 [US4] Implement TodoManager.filter_by_status() method in src/todo_manager.py
- [ ] T023 [US4] Implement TodoManager.filter_by_priority() method in src/todo_manager.py
- [ ] T024 [US4] Implement TodoManager.filter_by_tag() method in src/todo_manager.py
- [ ] T025 [US4] Add filter command parsing to main.py command dispatcher
- [ ] T026 [US4] Implement filter command with sub-options (status/priority/tag) in main.py

## Phase 7: User Story 5 - Sort Tasks (Priority: P3)

**Goal**: Enable users to sort tasks by priority, alphabetical order, or creation date.

**Independent Test Criteria**:
- Can sort tasks by priority (high to low)
- Can sort tasks alphabetically by title
- Can sort tasks by creation date (oldest to newest)

**Tasks**:

- [ ] T027 [US5] Implement TodoManager.sort_by_criteria() method in src/todo_manager.py
- [ ] T028 [US5] Add sort command parsing to main.py command dispatcher
- [ ] T029 [US5] Implement priority sorting logic (high → low) in todo_manager.py
- [ ] T030 [US5] Implement alphabetical sorting by title in todo_manager.py
- [ ] T031 [US5] Implement creation date sorting (oldest → newest) in todo_manager.py

## Phase 8: Polish & Cross-Cutting Concerns

- [ ] T032 Update help text to include new commands and functionality in main.py
- [ ] T033 Add error handling for invalid priority values in input validation
- [ ] T034 Add error handling for malformed tag inputs in input validation
- [ ] T035 Test ANSI color compatibility on different platforms
- [ ] T036 Perform regression testing to ensure all basic features still work
- [ ] T037 Update README.md with documentation for new features
- [ ] T038 Run all basic commands to confirm no functionality was broken
- [ ] T039 Verify all acceptance criteria from spec are met
- [ ] T040 Conduct final testing of all new functionality

## Parallel Execution Opportunities

- Tasks T004-T007 (foundational Task model changes) can be worked on in parallel
- User stories 1 and 2 (priority and tags) can be developed in parallel after foundational changes
- User stories 3, 4, and 5 (search, filter, sort) can be developed in parallel after Task model updates
- Each user story's implementation can be tested independently before integration