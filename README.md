# In-Memory Todo CLI Application

A simple command-line todo application that stores tasks purely in memory, with no persistence mechanism. The application provides a simple interactive interface for managing tasks with five core functionalities: adding, viewing, updating, deleting, and marking tasks as complete/incomplete.

## Features

- Add tasks with title and optional description
- View all tasks with status indicators
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- Interactive command-line interface
- **NEW**: Assign priority levels (high, medium, low) to tasks
- **NEW**: Add tags to tasks for categorization
- **NEW**: Search tasks by keyword in title, description, or tags
- **NEW**: Filter tasks by status, priority, or tag
- **NEW**: Sort tasks by priority, alphabetical order, or creation date
- **NEW**: Color-coded priority indicators in the task list

## Prerequisites

- Python 3.13 or higher
- UV package manager

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Create a virtual environment using UV:
   ```bash
   uv venv
   ```

3. Activate the virtual environment:
   ```bash
   # On Windows:
   .venv\Scripts\activate

   # On macOS/Linux:
   source .venv/bin/activate
   ```

4. Install dependencies (if any):
   ```bash
   uv pip install -r requirements.txt
   # or if no requirements.txt exists:
   pip install -e .
   ```

## Usage

Run the application:

```bash
python src/main.py
```

Once the application starts, you can use the following commands:

- `add` - Add a new task (with prompts for priority and tags)
- `list` - List all tasks with status, priority, and tags
- `update <id>` - Update a task by ID (including priority and tags)
- `delete <id>` - Delete a task by ID
- `complete <id>` or `done <id>` - Mark task as complete/incomplete
- `search <keyword>` - Search tasks by keyword in title, description, or tags
- `filter status <value>` - Filter tasks by status (completed, pending, all)
- `filter priority <value>` - Filter tasks by priority (high, medium, low, all)
- `filter tag <tagname>` - Filter tasks by tag
- `sort <criteria>` - Sort tasks by criteria (priority, alpha, created)
- `help` - Show available commands
- `quit` or `exit` - Exit the application

## New Features Documentation

### Priority Levels
Each task can have one of three priority levels:
- **High** - Critical tasks that need immediate attention
- **Medium** - Regular tasks with standard urgency
- **Low** - Tasks that can be deferred

Priority levels are displayed with color-coded indicators: [H] for high (red), [M] for medium (yellow), and [L] for low (green).

### Tags
Tasks can be tagged with multiple labels for categorization:
- Separate multiple tags with commas (e.g., "work,urgent,meeting")
- Tags appear as #tag1 #tag2 in the task list
- Use tags to group related tasks together

### Search
Search through all tasks for a specific keyword:
- Searches in title, description, and tags
- Case-insensitive matching
- Displays all matching tasks

### Filter
Narrow down the task list based on specific criteria:
- Filter by completion status (completed, pending, all)
- Filter by priority level (high, medium, low, all)
- Filter by specific tag

### Sort
Reorder the task list based on different criteria:
- Sort by priority (high to low)
- Sort alphabetically by title
- Sort by creation date (oldest to newest)

## Architecture

The application follows a modular architecture with three main components:

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────────┐
│   main.py       │    │ todo_manager.py  │    │     task.py         │
│                 │    │                  │    │                     │
│ - Console loop  │───▶│ - Task storage   │───▶│ - Task data model   │
│ - Command       │    │ - CRUD ops       │    │ - ID, title, desc,  │
│   parsing       │    │ - Validation     │    │   completed status  │
│ - User prompts  │    │ - Search/Filter  │    │ - Priority, Tags    │
└─────────────────┘    └──────────────────┘    └─────────────────────┘
```

- `Task`: Represents a single todo item with ID, title, description, completion status, priority, and tags
- `TodoManager`: Manages the collection of tasks with methods for CRUD operations, search, filter, and sort
- `main`: Contains the interactive console loop and command parsing logic

## License

This project is part of a hackathon and is released under the terms specified in the license file.