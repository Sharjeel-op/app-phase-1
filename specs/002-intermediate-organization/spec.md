# Feature Specification: Intermediate Organization Features for Todo CLI

**Feature Branch**: `002-intermediate-organization`
**Created**: 2026-02-08
**Status**: Draft
**Input**: User description: "Create a new detailed specification file for upgrading the existing Phase I in-memory Todo CLI application to Intermediate Level (Organization & Usability), while strictly preserving and building upon all 5 basic features already implemented (Add Task with title+description, View/List with status, Update details, Delete by ID, Mark Complete/Incomplete toggle). This is Phase II: Intermediate. After this spec is approved/implemented, we will create a separate spec for Phase III: Advanced. Project Context (current state from previous spec-001 or equivalent): - Pure in-memory storage (list or dict of Task objects, lost on exit) - Interactive console loop with simple command parsing (add, list, update <id>, delete <id>, complete <id>, help, quit) - Task model: id (auto-increment int), title (str required), description (str optional), completed (bool) - Vanilla Python 3.13+, no external dependencies, clean code per constitution (PEP 8, type hints, modularity: likely Task class, TodoManager, main console in src/) - All basic features fully working and demonstrated New Intermediate Requirements (add these on top of basic – do NOT remove or break existing behavior): 1. Priorities - Each task can have a priority: high, medium, low (default: medium) - When adding a task, prompt user to choose priority (or accept default) - When updating, allow changing priority - Display priority in list output (e.g., [HIGH], [MED], [LOW] with colors via ANSI if possible, no extra libs) 2. Tags / Categories / Labels - Each task can have multiple tags (e.g., work, home, personal, urgent, shopping) - When adding/updating, allow entering comma-separated tags (or none) - Display tags in list output (e.g., #work #urgent) 3. Search - New command: search <keyword> - Search matches keyword (case-insensitive) in title, description, or tags - Show matching tasks in same formatted list style as 'list' 4. Filter - New commands: - filter status completed / pending / all (default all) - filter priority high / medium / low / all - filter tag <tagname> (show only tasks with that tag) - Can chain/combine in future, but for MVP: separate commands or simple one-at-a-time 5. Sort - New command: sort <criteria> - Criteria: priority (high→low), due-date (soonest first, but no due dates yet so placeholder), alpha (title A-Z), created (old→new) - Reorder the in-memory list and show sorted when listing (affect future 'list' until resorted or restart) User Stories / Use Cases: - As a user, I want to assign priority to tasks so I can focus on important ones first. - As a user, I want to tag tasks with categories so I can group them (e.g., work vs personal). - As a user, I want to quickly find tasks by keyword in title/desc/tags. - As a user, I want to filter the list to see only completed/pending/high-priority/tagged items. - As a user, I want to sort my tasks by priority or alphabetically for better organization. Functional Requirements Details: - Extend Task model: add priority (str enum-like: 'high','medium','low'), tags (list[str]) - Update TodoManager: add methods for search(keyword), filter_status(status), filter_priority(prio), filter_tag(tag), sort_by(criteria) - Update list output: include priority and tags columns/ indicators - Add new commands to parser: search, filter status/priority/tag, sort - When adding task: after title+desc, prompt for priority and tags - When updating: allow updating priority and tags (add/replace) - Keep all basic commands unchanged (add without priority/tags still works with defaults) - Error handling: invalid priority, unknown tag filter, etc. Non-Functional: - Still in-memory only (no persistence yet) - Keep console UX clean and interactive (good prompts, validation) - No new dependencies - Maintain modularity and clean code Acceptance Criteria (testable): - Add task → can set priority and tags → visible in list - List → shows priority and tags for each task - Update task → can change priority/tags - Search "meeting" → shows tasks containing "meeting" in title/desc/tags - Filter priority high → only high priority tasks shown - Sort priority → high tasks first - All basic features still work exactly as before (regression-free) Out of Scope for Intermediate (Phase II): - Due dates / recurring / reminders / notifications (for Advanced Phase III) - Persistence (files/DB) - GUI / web / mobile - Advanced filtering (AND/OR combinations) - Task dependencies / subtasks This spec should be named something like spec-002-intermediate-organization.md After implementation of this, we will create spec-003-advanced.md for recurring + due dates + reminders. Output only the clean Markdown content for the new specification file — structured, detailed, and exhaustive for guiding /sp.plan and /sp.implement."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Assign Priority to Tasks (Priority: P1)

As a user, I want to assign priority to tasks so I can focus on important ones first. I need to be able to set a priority level (high, medium, low) when creating a new task or update the priority of an existing task. When viewing the task list, I should see the priority level displayed clearly for each task.

**Why this priority**: This is the most critical enhancement as it directly impacts how users organize and prioritize their work, allowing them to focus on important tasks first.

**Independent Test**: Can be fully tested by adding a task with a priority level and verifying that the priority is displayed in the list view. This delivers immediate value by helping users identify important tasks at a glance.

**Acceptance Scenarios**:

1. **Given** I am using the Todo CLI application, **When** I add a new task and specify a priority level, **Then** the task is saved with that priority and displayed with the priority indicator in the list.
2. **Given** I have tasks with different priorities, **When** I view the task list, **Then** I can see the priority level for each task (e.g., [HIGH], [MED], [LOW]).
3. **Given** I have a task with a certain priority, **When** I update the task's priority, **Then** the task's priority is changed and reflected in the list view.

---

### User Story 2 - Tag Tasks with Categories (Priority: P1)

As a user, I want to tag tasks with categories so I can group them (e.g., work vs personal). I need to be able to add multiple tags to a task when creating it or update tags for an existing task. When viewing the task list, I should see the tags associated with each task.

**Why this priority**: This is equally critical as priorities because it allows users to categorize and group their tasks in meaningful ways, improving organization and searchability.

**Independent Test**: Can be fully tested by adding a task with tags and verifying that the tags are displayed in the list view. This delivers value by allowing users to categorize their tasks.

**Acceptance Scenarios**:

1. **Given** I am using the Todo CLI application, **When** I add a new task and specify tags, **Then** the task is saved with those tags and displayed with the tags in the list.
2. **Given** I have tasks with different tags, **When** I view the task list, **Then** I can see the tags for each task (e.g., #work #urgent).
3. **Given** I have a task with certain tags, **When** I update the task's tags, **Then** the task's tags are changed and reflected in the list view.

---

### User Story 3 - Search Tasks by Keyword (Priority: P2)

As a user, I want to quickly find tasks by keyword in title, description, or tags. I need to be able to enter a search command followed by a keyword, and the system should return all tasks that contain that keyword in the title, description, or tags.

**Why this priority**: This significantly improves usability by allowing users to quickly locate specific tasks among potentially many tasks.

**Independent Test**: Can be fully tested by creating multiple tasks with different content, then searching for a keyword that appears in one of them. This delivers value by making it easier to find specific tasks.

**Acceptance Scenarios**:

1. **Given** I have multiple tasks with various titles, descriptions, and tags, **When** I use the search command with a keyword, **Then** the system shows all tasks containing that keyword in title, description, or tags.
2. **Given** I search for a keyword that doesn't exist in any task, **When** I execute the search command, **Then** the system shows an appropriate message indicating no matches were found.

---

### User Story 4 - Filter Tasks (Priority: P2)

As a user, I want to filter the list to see only completed/pending/high-priority/tagged items. I need to be able to use filter commands to narrow down the displayed tasks based on their status, priority, or tags.

**Why this priority**: This enhances the user's ability to focus on specific subsets of tasks, improving productivity and organization.

**Independent Test**: Can be fully tested by creating tasks with different statuses and priorities, then applying filters to see only certain types of tasks. This delivers value by allowing users to focus on relevant tasks.

**Acceptance Scenarios**:

1. **Given** I have tasks with different statuses (completed/pending), **When** I use the filter status command, **Then** only tasks with the specified status are displayed.
2. **Given** I have tasks with different priorities, **When** I use the filter priority command, **Then** only tasks with the specified priority are displayed.
3. **Given** I have tasks with different tags, **When** I use the filter tag command, **Then** only tasks with the specified tag are displayed.

---

### User Story 5 - Sort Tasks (Priority: P3)

As a user, I want to sort my tasks by priority or alphabetically for better organization. I need to be able to use a sort command to reorder the tasks based on different criteria.

**Why this priority**: This provides additional organization capabilities that help users manage their tasks more effectively.

**Independent Test**: Can be fully tested by creating multiple tasks and then sorting them by different criteria. This delivers value by allowing users to view tasks in a preferred order.

**Acceptance Scenarios**:

1. **Given** I have tasks with different priorities, **When** I use the sort priority command, **Then** tasks are displayed with high priority tasks first, followed by medium, then low.
2. **Given** I have tasks with different titles, **When** I use the sort alpha command, **Then** tasks are displayed alphabetically by title.

---

### Edge Cases

- What happens when a user enters an invalid priority level (not high, medium, or low)?
- How does the system handle empty or malformed tag inputs?
- What happens when a user searches for a keyword that matches multiple tasks?
- How does the system handle combining multiple filters?
- What happens when a user tries to sort an empty task list?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST extend the Task model to include a priority property that can have values of 'high', 'medium', or 'low' with 'medium' as the default
- **FR-002**: System MUST extend the Task model to include a tags property that stores a list of strings
- **FR-003**: System MUST allow users to specify priority and tags when adding a new task
- **FR-004**: System MUST allow users to update priority and tags when modifying an existing task
- **FR-005**: System MUST display priority and tags for each task in the list view
- **FR-006**: System MUST provide a search command that finds tasks containing a keyword in title, description, or tags (case-insensitive)
- **FR-007**: System MUST provide a filter command to show tasks by status (completed, pending, all)
- **FR-008**: System MUST provide a filter command to show tasks by priority (high, medium, low, all)
- **FR-009**: System MUST provide a filter command to show tasks by tag (show only tasks with a specific tag)
- **FR-010**: System MUST provide a sort command to reorder tasks by priority (high to low)
- **FR-011**: System MUST provide a sort command to reorder tasks alphabetically by title
- **FR-012**: System MUST provide a sort command to reorder tasks by creation date (oldest to newest)
- **FR-013**: System MUST preserve all existing functionality (Add, View/List, Update, Delete, Mark Complete/Incomplete) without changes
- **FR-014**: System MUST validate priority input to ensure it's one of the allowed values (high, medium, low)
- **FR-015**: System MUST handle comma-separated tags when adding or updating tasks

### Key Entities

- **Task**: Represents a single task with properties including id (auto-increment integer), title (required string), description (optional string), completed (boolean), priority (string with values 'high', 'medium', 'low' with 'medium' as default), and tags (list of strings)
- **TodoManager**: Manages the collection of tasks, providing methods for adding, viewing, updating, deleting, marking complete/incomplete, searching, filtering, and sorting tasks
- **ConsoleInterface**: Handles user input and output in the command-line interface, parsing commands and displaying task information

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a task with priority and tags in under 30 seconds
- **SC-002**: Users can filter tasks by priority, status, or tag and see results in under 2 seconds
- **SC-003**: Users can search for tasks by keyword and see results in under 2 seconds
- **SC-004**: Users can sort tasks by priority, alphabetical order, or creation date and see results in under 2 seconds
- **SC-005**: 95% of users can successfully add a task with priority and tags on their first attempt
- **SC-006**: All existing functionality (Add, View/List, Update, Delete, Mark Complete/Incomplete) continues to work without regression
- **SC-007**: Users can identify task priority and tags visually in the list view without confusion