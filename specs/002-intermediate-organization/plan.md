# Plan: Phase II - Intermediate Organization & Usability Features

## Overview
This plan outlines the implementation of intermediate organization features for the existing in-memory Todo CLI application. The key changes include extending the Task model with priority and tags, adding search, filter, and sort capabilities to the TodoManager, and enhancing the console interface to support new commands. The implementation will maintain 100% backward compatibility with existing functionality while adding new organizational capabilities. The estimated effort is moderate (~200-350 additional lines of code) with a low risk level since all changes are additive and don't modify existing core functionality.

Key decisions include:
- Extending the existing Task class with priority (str: 'high'|'medium'|'low', default 'medium') and tags (list[str], default [])
- Adding new methods to TodoManager for search, filter, and sort operations
- Enhancing display formatting to include priority indicators and tags using ANSI escape codes for color
- Keeping all existing functionality intact with no regressions

## Architecture & Design Updates
### Component Changes

#### Task Model Extension
- Add `priority` attribute (str: 'high'|'medium'|'low', default 'medium')
- Add `tags` attribute (list[str], default [])
- Update `__init__` to accept priority and tags parameters
- Update `__str__` and `__repr__` methods to include priority and tags in output
- Add validation for priority values

#### TodoManager Updates
- Add `search_by_keyword(self, keyword)` method to find tasks containing keyword in title, description, or tags
- Add `filter_by_status(self, status)` method to filter tasks by completion status
- Add `filter_by_priority(self, priority)` method to filter tasks by priority level
- Add `filter_by_tag(self, tag)` method to filter tasks by specific tag
- Add `sort_by_criteria(self, criteria)` method to sort tasks by priority, title, or creation date
- Update `list_tasks()` method to display priority and tags with ANSI color formatting

#### Console Interface (main.py) Updates
- Extend command parser to handle new commands: `search <keyword>`, `filter status/priority/tag <value>`, `sort <criteria>`
- Add new prompt flows when adding tasks to collect priority and tags (with defaults/skip options)
- Update help text to include new commands and functionality

#### Storage
- Continue using pure in-memory storage (list or dict of Task objects)
- Sorting will reorder the in-memory list in place
- No persistence changes required

### Data Flow Diagram
```
User Input
    ↓
Command Parser (main.py)
    ↓
TodoManager Methods
    ├── search_by_keyword()
    ├── filter_by_*()
    ├── sort_by_criteria()
    └── list_tasks() → Enhanced display with priority/tags
    ↓
Task Objects (with priority & tags)
    ↓
Formatted Output (with ANSI colors)
```

## Technology & Constraints Reminder
- Python 3.13+ only, no new external libraries (use built-ins + ANSI escapes for color)
- Keep UV setup, clean code (PEP 8, type hints, enums if helpful for priority)
- Modular: avoid bloating classes; add helper functions where needed
- Follow DRY principle and single responsibility for classes/functions
- Include type hints for better code clarity
- Maintain clean separation between business logic and presentation layers

## Implementation Sequence
1. **Update Task model** - Add priority & tags fields, update __init__, __str__/__repr__ for better display
   - Modify `src/task.py` to add priority and tags attributes
   - Add validation for priority values
   - Update string representation to include priority and tags
   - Acceptance check: Create a task with priority and tags, verify they're stored and displayed correctly

2. **Extend TodoManager with new filter/search/sort methods** - Implement each method with clear docstrings
   - Add `search_by_keyword()` method to find tasks by keyword in title, description, or tags
   - Add `filter_by_status()`, `filter_by_priority()`, `filter_by_tag()` methods
   - Add `sort_by_criteria()` method with support for priority, title, and creation date sorting
   - Handle defaults and edge cases (empty list, no matches, invalid inputs)
   - Acceptance check: Test each filtering/sorting method individually with sample data

3. **Enhance list/view formatting in TodoManager** - Add priority color and tags display using ANSI codes
   - Update `list_tasks()` method to include priority indicators and tags
   - Implement ANSI color codes for different priority levels (red for high, yellow for medium, green for low)
   - Format tags as #tag1 #tag2
   - Acceptance check: Display tasks with colored priority indicators and tags

4. **Extend console command parser/dispatcher in main.py** - Add parsing logic for new commands
   - Add command parsing for `search <keyword>`, `filter status/priority/tag <value>`, `sort <criteria>`
   - Implement command dispatcher to route to appropriate TodoManager methods
   - Add new prompt flows when adding tasks to collect priority and tags
   - Acceptance check: Successfully execute new commands and see expected results

5. **Update add & update flows to collect/set priority & tags** - Add prompts for priority and tags during task creation/modification
   - Modify add_task() to prompt for priority (with default) and tags (comma-separated)
   - Modify update_task() to allow changing priority and tags
   - Provide options to skip setting priority/tags (use defaults)
   - Acceptance check: Add and update tasks with priority and tags successfully

6. **Add help text updates for new commands** - Update help output to include new functionality
   - Add descriptions for search, filter, and sort commands
   - Include usage examples for new commands
   - Acceptance check: Help command shows information about new features

7. **Manual regression + new-feature testing pass** - Test all functionality to ensure no regressions
   - Verify all existing functionality still works (Add, List, Update, Delete, Mark Complete/Incomplete)
   - Test all new functionality according to acceptance criteria
   - Acceptance check: All basic features work as before, new features work as specified

## Task Decomposition Hints
Suggested granular tasks for /sp.tasks:
1. Add priority field to Task class with validation
2. Add tags field to Task class as list[str]
3. Update Task.__str__ to include priority and tags
4. Implement TodoManager.search_by_keyword() method
5. Implement TodoManager.filter_by_status() method
6. Implement TodoManager.filter_by_priority() method
7. Implement TodoManager.filter_by_tag() method
8. Implement TodoManager.sort_by_criteria() method
9. Enhance list_tasks() to display priority with ANSI colors
10. Add tags display to list_tasks() output
11. Update main.py command parser to handle search command
12. Update main.py command parser to handle filter commands
13. Update main.py command parser to handle sort command
14. Add priority/tag prompts to add_task flow
15. Add priority/tag update options to update_task flow

## Risks & Mitigations
- **Parsing complexity for new commands** → Use simple if-elif or dict-based dispatcher with clear command structure
- **ANSI color compatibility (Windows vs Unix)** → Test ANSI codes on both platforms or provide simple text fallbacks
- **Performance on large lists (sort/filter)** → Acceptable for in-memory MVP (<1000 tasks), optimize only if needed
- **User input validation (invalid priority/tag)** → Add clear error messages and reprompt functionality
- **Regression of existing functionality** → Thorough testing of all basic features after implementing new ones

## Testing Strategy
- **Manual console scenarios:**
  - Add tasks with different priorities/tags → verify display with ANSI colors
  - Update priority/tags on existing task
  - search "work" → matches title/desc/tags
  - filter priority high → only high priority shown
  - sort priority → high priority tasks first in list
  - Run all basic commands before/after → confirm no breakage

- **Edge cases:**
  - Empty task list with all operations
  - No tags on a task
  - Invalid filter values (should show error message)
  - Long tags list that exceeds display width
  - Case-insensitive search functionality
  - Multiple tags on a single task

- **Regression testing:**
  - All basic commands (add, list, update, delete, complete) continue to work
  - Existing task properties (id, title, description, completed) remain functional
  - Error handling for invalid IDs continues to work properly