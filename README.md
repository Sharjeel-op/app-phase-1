# In-Memory Todo CLI Application

A simple command-line todo application that stores tasks purely in memory, with no persistence mechanism. The application provides a simple interactive interface for managing tasks with five core functionalities: adding, viewing, updating, deleting, and marking tasks as complete/incomplete.

## Features

- Add tasks with title and optional description
- View all tasks with status indicators
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- Interactive command-line interface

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

- `add` - Add a new task
- `list` - List all tasks
- `update <id>` - Update a task by ID
- `delete <id>` - Delete a task by ID
- `complete <id>` or `done <id>` - Mark task as complete/incomplete
- `help` - Show available commands
- `quit` or `exit` - Exit the application

## Architecture

The application follows a modular architecture with three main components:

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

## License

This project is part of a hackathon and is released under the terms specified in the license file.