---
id: "001"
title: "plan-implementation"
stage: "plan"
date: "2026-02-08"
model: "Qwen"
feature: "002-intermediate-organization"
branch: "002-intermediate-organization"
user: "user"
command: "/sp.plan Generate a detailed technical implementation plan (plan.md or plan-002-intermediate-organization.md) for the newly created specification (spec-002-intermediate-organization.md or equivalent) in this Spec-Kit Plus project.\n\nStrictly follow the constitution.md rules and build ONLY on the existing Phase I basic features (already implemented and working: Add, List/View, Update, Delete, Mark Complete/Incomplete with in-memory storage, interactive console loop, Task class, TodoManager, main.py, etc.).\n\nThis plan is for Phase II: Intermediate (Organization & Usability) — adding Priorities, Tags, Search, Filter, Sort — while preserving 100% of basic functionality (no regressions).\n\nPlan Goals & Structure:\nFollow Spec-Kit Plus /sp.plan conventions: focus on the \"HOW\" (technical choices, architecture changes, sequencing, breakdowns) while aligning perfectly with the spec's requirements, user stories, acceptance criteria, and out-of-scope items.\n\nRequired Sections in the generated plan.md (use these exact headings in Markdown):\n\n# Plan: Phase II - Intermediate Organization & Usability Features\n\n## Overview\n- High-level summary of changes\n- Key decisions (e.g., extend existing Task class, add new methods to TodoManager, enhance display formatting with ANSI colors for priority)\n- Estimated effort/complexity for hackathon (aim for incremental, testable additions: ~150-300 extra LOC)\n- Risk level (low — all additive, basic features untouched)\n\n## Architecture & Design Updates\n- Changes to existing components:\n  - Extend Task model/class: add priority (str: 'high'|'medium'|'low', default 'medium'), tags (list[str], default [])\n  - TodoManager: new methods (search_by_keyword, filter_by_status, filter_by_priority, filter_by_tag, sort_by_criteria)\n  - Console interface (main.py): extend command parser to handle new commands (search <kw>, filter status/priority/tag <val>, sort <criteria>)\n  - List output: enhance formatting to include priority indicator and tags (use ANSI escape codes for colored priority, no deps)\n- Text-based diagram (ASCII or simple Mermaid) showing updated data flow / component responsibilities\n- Storage: still pure in-memory (list or dict of Task objects); sort will reorder the list in place\n\n## Technology & Constraints Reminder\n- Python 3.13+ only, no new external libraries (use built-ins + ANSI escapes for color)\n- Keep UV setup, clean code (PEP 8, type hints, enums if helpful for priority)\n- Modular: avoid bloating classes; add helper functions where needed\n\n## Implementation Sequence\nProvide a numbered, logical order of steps (dependencies first):\n1. Update Task model (add priority & tags fields, update __init__, __str__/__repr__ for better display)\n2. Extend TodoManager with new filter/search/sort methods\n   - Implement each method with clear docstrings\n   - Handle defaults and edge cases (empty list, no matches, invalid inputs)\n3. Enhance list/view formatting in TodoManager or display helper (add priority color + tags)\n4. Extend console command parser / dispatcher in main.py\n   - Add parsing logic for new commands (search, filter ..., sort ...)\n   - Add new prompt flows (e.g., when adding: ask for priority choice and tags input)\n5. Update add & update flows to collect/set priority & tags (with defaults/skip options)\n6. Add help text updates for new commands\n7. Manual regression + new-feature testing pass\n\nFor each major step include:\n- Brief description\n- Key functions/methods to add/modify\n- Dependencies (e.g., Task updated before TodoManager methods)\n- Quick acceptance check (ties back to spec criteria)\n\n## Task Decomposition Hints\nSuggest 10-15 granular tasks this plan will feed into /sp.tasks (e.g., \"Add priority field to Task class\", \"Implement TodoManager.sort_by('priority')\", \"Add ANSI color to list output for high priority\")\n\n## Risks & Mitigations\n- Parsing complexity for new commands → use simple if-elif or dict-based dispatcher\n- ANSI color compatibility (Windows vs Unix) → use fallback or simple text indicators\n- Performance on large lists (sort/filter) → acceptable for in-memory MVP (<1000 tasks)\n- User input validation (invalid priority/tag) → add clear error messages and reprompt\n\n## Testing Strategy\n- Manual console scenarios:\n  - Add tasks with different priorities/tags → verify display\n  - Update priority/tags on existing task\n  - search \"work\" → matches title/desc/tags\n  - filter priority high → only high shown\n  - sort priority → high first in list\n  - Run all basic commands before/after → confirm no breakage\n- Edge cases: empty list, no tags, invalid filter values, long tags list\n\nOutput ONLY the clean Markdown content for the plan file — no extra text or commentary. Make it detailed, actionable, incremental, and realistic for quick hackathon implementation (build & test one feature at a time)."
labels: ["plan", "implementation", "architecture"]
spec: "D:\\todo\\specs\\002-intermediate-organization\\spec.md"
ticket: null
adr: null
pr: null
files_yaml:
  - "D:\\todo\\specs\\002-intermediate-organization\\plan.md"
tests_yaml: []
prompt_text: "/sp.plan Generate a detailed technical implementation plan (plan.md or plan-002-intermediate-organization.md) for the newly created specification (spec-002-intermediate-organization.md or equivalent) in this Spec-Kit Plus project.\n\nStrictly follow the constitution.md rules and build ONLY on the existing Phase I basic features (already implemented and working: Add, List/View, Update, Delete, Mark Complete/Incomplete with in-memory storage, interactive console loop, Task class, TodoManager, main.py, etc.).\n\nThis plan is for Phase II: Intermediate (Organization & Usability) — adding Priorities, Tags, Search, Filter, Sort — while preserving 100% of basic functionality (no regressions).\n\nPlan Goals & Structure:\nFollow Spec-Kit Plus /sp.plan conventions: focus on the \"HOW\" (technical choices, architecture changes, sequencing, breakdowns) while aligning perfectly with the spec's requirements, user stories, acceptance criteria, and out-of-scope items.\n\nRequired Sections in the generated plan.md (use these exact headings in Markdown):\n\n# Plan: Phase II - Intermediate Organization & Usability Features\n\n## Overview\n- High-level summary of changes\n- Key decisions (e.g., extend existing Task class, add new methods to TodoManager, enhance display formatting with ANSI colors for priority)\n- Estimated effort/complexity for hackathon (aim for incremental, testable additions: ~150-300 extra LOC)\n- Risk level (low — all additive, basic features untouched)\n\n## Architecture & Design Updates\n- Changes to existing components:\n  - Extend Task model/class: add priority (str: 'high'|'medium'|'low', default 'medium'), tags (list[str], default [])\n  - TodoManager: new methods (search_by_keyword, filter_by_status, filter_by_priority, filter_by_tag, sort_by_criteria)\n  - Console interface (main.py): extend command parser to handle new commands (search <kw>, filter status/priority/tag <val>, sort <criteria>)\n  - List output: enhance formatting to include priority indicator and tags (use ANSI escape codes for colored priority, no deps)\n- Text-based diagram (ASCII or simple Mermaid) showing updated data flow / component responsibilities\n- Storage: still pure in-memory (list or dict of Task objects); sort will reorder the list in place\n\n## Technology & Constraints Reminder\n- Python 3.13+ only, no new external libraries (use built-ins + ANSI escapes for color)\n- Keep UV setup, clean code (PEP 8, type hints, enums if helpful for priority)\n- Modular: avoid bloating classes; add helper functions where needed\n\n## Implementation Sequence\nProvide a numbered, logical order of steps (dependencies first):\n1. Update Task model (add priority & tags fields, update __init__, __str__/__repr__ for better display)\n2. Extend TodoManager with new filter/search/sort methods\n   - Implement each method with clear docstrings\n   - Handle defaults and edge cases (empty list, no matches, invalid inputs)\n3. Enhance list/view formatting in TodoManager or display helper (add priority color + tags)\n4. Extend console command parser / dispatcher in main.py\n   - Add parsing logic for new commands (search, filter ..., sort ...)\n   - Add new prompt flows (e.g., when adding: ask for priority choice and tags input)\n5. Update add & update flows to collect/set priority & tags (with defaults/skip options)\n6. Add help text updates for new commands\n7. Manual regression + new-feature testing pass\n\nFor each major step include:\n- Brief description\n- Key functions/methods to add/modify\n- Dependencies (e.g., Task updated before TodoManager methods)\n- Quick acceptance check (ties back to spec criteria)\n\n## Task Decomposition Hints\nSuggest 10-15 granular tasks this plan will feed into /sp.tasks (e.g., \"Add priority field to Task class\", \"Implement TodoManager.sort_by('priority')\", \"Add ANSI color to list output for high priority\")\n\n## Risks & Mitigations\n- Parsing complexity for new commands → use simple if-elif or dict-based dispatcher\n- ANSI color compatibility (Windows vs Unix) → use fallback or simple text indicators\n- Performance on large lists (sort/filter) → acceptable for in-memory MVP (<1000 tasks)\n- User input validation (invalid priority/tag) → add clear error messages and reprompt\n\n## Testing Strategy\n- Manual console scenarios:\n  - Add tasks with different priorities/tags → verify display\n  - Update priority/tags on existing task\n  - search \"work\" → matches title/desc/tags\n  - filter priority high → only high shown\n  - sort priority → high first in list\n  - Run all basic commands before/after → confirm no breakage\n- Edge cases: empty list, no tags, invalid filter values, long tags list\n\nOutput ONLY the clean Markdown content for the plan file — no extra text or commentary. Make it detailed, actionable, incremental, and realistic for quick hackathon implementation (build & test one feature at a time)."
response_text: "# Plan: Phase II - Intermediate Organization & Usability Features\n\n## Overview\nThis plan outlines the implementation of intermediate organization features for the existing in-memory Todo CLI application. The key changes include extending the Task model with priority and tags, adding search, filter, and sort capabilities to the TodoManager, and enhancing the console interface to support new commands. The implementation will maintain 100% backward compatibility with existing functionality while adding new organizational capabilities. The estimated effort is moderate (~200-350 additional lines of code) with a low risk level since all changes are additive and don't modify existing core functionality.\n\nKey decisions include:\n- Extending the existing Task class with priority (str: 'high'|'medium'|'low', default 'medium') and tags (list[str], default [])\n- Adding new methods to TodoManager for search, filter, and sort operations\n- Enhancing display formatting to include priority indicators and tags using ANSI escape codes for color\n- Keeping all existing functionality intact with no regressions\n\n## Architecture & Design Updates\n### Component Changes\n\n#### Task Model Extension\n- Add `priority` attribute (str: 'high'|'medium'|'low', default 'medium')\n- Add `tags` attribute (list[str], default [])\n- Update `__init__` to accept priority and tags parameters\n- Update `__str__` and `__repr__` methods to include priority and tags in output\n- Add validation for priority values\n\n#### TodoManager Updates\n- Add `search_by_keyword(self, keyword)` method to find tasks containing keyword in title, description, or tags\n- Add `filter_by_status(self, status)` method to filter tasks by completion status\n- Add `filter_by_priority(self, priority)` method to filter tasks by priority level\n- Add `filter_by_tag(self, tag)` method to filter tasks by specific tag\n- Add `sort_by_criteria(self, criteria)` method to sort tasks by priority, title, or creation date\n- Update `list_tasks()` method to display priority and tags with ANSI color formatting\n\n#### Console Interface (main.py) Updates\n- Extend command parser to handle new commands: `search <keyword>`, `filter status/priority/tag <value>`, `sort <criteria>`\n- Add new prompt flows when adding tasks to collect priority and tags (with defaults/skip options)\n- Update help text to include new commands and functionality\n\n#### Storage\n- Continue using pure in-memory storage (list or dict of Task objects)\n- Sorting will reorder the in-memory list in place\n- No persistence changes required\n\n### Data Flow Diagram\n```\nUser Input\n    ↓\nCommand Parser (main.py)\n    ↓\nTodoManager Methods\n    ├── search_by_keyword()\n    ├── filter_by_*()\n    ├── sort_by_criteria()\n    └── list_tasks() → Enhanced display with priority/tags\n    ↓\nTask Objects (with priority & tags)\n    ↓\nFormatted Output (with ANSI colors)\n```\n\n## Technology & Constraints Reminder\n- Python 3.13+ only, no new external libraries (use built-ins + ANSI escapes for color)\n- Keep UV setup, clean code (PEP 8, type hints, enums if helpful for priority)\n- Modular: avoid bloating classes; add helper functions where needed\n- Follow DRY principle and single responsibility for classes/functions\n- Include type hints for better code clarity\n- Maintain clean separation between business logic and presentation layers\n\n## Implementation Sequence\n1. **Update Task model** - Add priority & tags fields, update __init__, __str__/__repr__ for better display\n   - Modify `src/task.py` to add priority and tags attributes\n   - Add validation for priority values\n   - Update string representation to include priority and tags\n   - Acceptance check: Create a task with priority and tags, verify they're stored and displayed correctly\n\n2. **Extend TodoManager with new filter/search/sort methods** - Implement each method with clear docstrings\n   - Add `search_by_keyword()` method to find tasks by keyword in title, description, or tags\n   - Add `filter_by_status()`, `filter_by_priority()`, `filter_by_tag()` methods\n   - Add `sort_by_criteria()` method with support for priority, title, and creation date sorting\n   - Handle defaults and edge cases (empty list, no matches, invalid inputs)\n   - Acceptance check: Test each filtering/sorting method individually with sample data\n\n3. **Enhance list/view formatting in TodoManager** - Add priority color and tags display using ANSI codes\n   - Update `list_tasks()` method to include priority indicators and tags\n   - Implement ANSI color codes for different priority levels (red for high, yellow for medium, green for low)\n   - Format tags as #tag1 #tag2\n   - Acceptance check: Display tasks with colored priority indicators and tags\n\n4. **Extend console command parser/dispatcher in main.py** - Add parsing logic for new commands\n   - Add command parsing for `search <keyword>`, `filter status/priority/tag <value>`, `sort <criteria>`\n   - Implement command dispatcher to route to appropriate TodoManager methods\n   - Add new prompt flows when adding tasks to collect priority and tags\n   - Acceptance check: Successfully execute new commands and see expected results\n\n5. **Update add & update flows to collect/set priority & tags** - Add prompts for priority and tags during task creation/modification\n   - Modify add_task() to prompt for priority (with default) and tags (comma-separated)\n   - Modify update_task() to allow changing priority and tags\n   - Provide options to skip setting priority/tags (use defaults)\n   - Acceptance check: Add and update tasks with priority and tags successfully\n\n6. **Add help text updates for new commands** - Update help output to include new functionality\n   - Add descriptions for search, filter, and sort commands\n   - Include usage examples for new commands\n   - Acceptance check: Help command shows information about new features\n\n7. **Manual regression + new-feature testing pass** - Test all functionality to ensure no regressions\n   - Verify all existing functionality still works (Add, List, Update, Delete, Mark Complete/Incomplete)\n   - Test all new functionality according to acceptance criteria\n   - Acceptance check: All basic features work as before, new features work as specified\n\n## Task Decomposition Hints\nSuggested granular tasks for /sp.tasks:\n1. Add priority field to Task class with validation\n2. Add tags field to Task class as list[str]\n3. Update Task.__str__ to include priority and tags\n4. Implement TodoManager.search_by_keyword() method\n5. Implement TodoManager.filter_by_status() method\n6. Implement TodoManager.filter_by_priority() method\n7. Implement TodoManager.filter_by_tag() method\n8. Implement TodoManager.sort_by_criteria() method\n9. Enhance list_tasks() to display priority with ANSI colors\n10. Add tags display to list_tasks() output\n11. Update main.py command parser to handle search command\n12. Update main.py command parser to handle filter commands\n13. Update main.py command parser to handle sort command\n14. Add priority/tag prompts to add_task flow\n15. Add priority/tag update options to update_task flow\n\n## Risks & Mitigations\n- **Parsing complexity for new commands** → Use simple if-elif or dict-based dispatcher with clear command structure\n- **ANSI color compatibility (Windows vs Unix)** → Test ANSI codes on both platforms or provide simple text fallbacks\n- **Performance on large lists (sort/filter)** → Acceptable for in-memory MVP (<1000 tasks), optimize only if needed\n- **User input validation (invalid priority/tag)** → Add clear error messages and reprompt functionality\n- **Regression of existing functionality** → Thorough testing of all basic features after implementing new ones\n\n## Testing Strategy\n- **Manual console scenarios:**\n  - Add tasks with different priorities/tags → verify display with ANSI colors\n  - Update priority/tags on existing task\n  - search \"work\" → matches title/desc/tags\n  - filter priority high → only high priority shown\n  - sort priority → high priority tasks first in list\n  - Run all basic commands before/after → confirm no breakage\n\n- **Edge cases:**\n  - Empty task list with all operations\n  - No tags on a task\n  - Invalid filter values (should show error message)\n  - Long tags list that exceeds display width\n  - Case-insensitive search functionality\n  - Multiple tags on a single task\n\n- **Regression testing:**\n  - All basic commands (add, list, update, delete, complete) continue to work\n  - Existing task properties (id, title, description, completed) remain functional\n  - Error handling for invalid IDs continues to work properly"
outcome: "Successfully created a detailed technical implementation plan for the Phase II intermediate organization features. The plan includes all required sections: Overview, Architecture & Design Updates, Technology & Constraints Reminder, Implementation Sequence, Task Decomposition Hints, Risks & Mitigations, and Testing Strategy. The agent context was also updated with the new technology and design decisions."
evaluation: "The implementation plan comprehensively covers all aspects of adding priority, tags, search, filter, and sort functionality to the existing Todo CLI application. It maintains backward compatibility while extending the existing architecture. The plan is detailed, actionable, and follows the required structure. The agent context update confirms that the new technology decisions have been incorporated into the agent's knowledge base."
---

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