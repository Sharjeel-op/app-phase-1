<!-- SYNC IMPACT REPORT
Version change: N/A -> 1.0.0
Modified principles: N/A (initial creation)
Added sections: All sections (initial creation)
Removed sections: N/A
Templates requiring updates: 
- ✅ .specify/templates/plan-template.md
- ✅ .specify/templates/spec-template.md  
- ✅ .specify/templates/tasks-template.md
Deferred items: None
-->

# Constitution

## Project Overview

This constitution establishes the non-negotiable principles, standards, and constraints for the development of a basic in-memory Todo command-line application in Python. This project is being developed as part of a hackathon and must adhere to the following immutable rules throughout its development lifecycle.

The application shall implement 5 core features:
- Add Task (with title and description)
- Delete Task (by ID)
- Update Task (modify details)
- View Task List (display all with status indicators)
- Mark as Complete (toggle completion status)

The application must demonstrate functionality for adding tasks, listing with status, updating, deleting by ID, and marking complete/incomplete.

## Technology Stack and Tools

- Always use Python 3.13 or higher for development
- Use UV for package management and virtual environments
- Integrate Spec-Kit Plus for spec-driven development workflow
- Use Qwen AI for generating or refining specs, plans, and code iterations
- No external dependencies beyond what's required for the core functionality and Spec-Kit Plus

## Coding Standards and Clean Code Principles

- Follow PEP 8 style guide for code formatting
- Use meaningful variable and function names that clearly express intent
- Adhere to DRY (Don't Repeat Yourself) principle
- Ensure single responsibility for classes and functions
- Include type hints where appropriate for better code clarity
- Write modular code with separated concerns (e.g., Task model, Todo manager, console interface)
- Maintain clean separation between business logic and presentation layers
- No external dependencies beyond Spec-Kit Plus; keep it vanilla Python

## Project Structure

- Use standard Python project layout: `/src` for source code, `/specify` for Spec-Kit artifacts
- Include `specs` history folder for all specification files
- Include `README.md` with setup instructions (e.g., `uv venv`, `uv pip install`, running the app)
- GitHub repository must include `constitution.md`, specs history, `/src`, `README.md`
- Organize source code in logical modules/packages within the `/src` directory

## Architectural Principles

- In-memory storage only: Use lists or dictionaries for tasks (no persistence)
- Command-line interface: Implement an interactive loop with input parsing for commands
- Error handling: Implement basic validation for inputs (e.g., invalid IDs, required fields)
- Immutability: Constitution rules are non-negotiable; all specs and implementations must align with them
- Minimalist design: Focus on core functionality without unnecessary complexity
- Testability: Design components to be easily testable

## Governance

### Ratification
This constitution was ratified on 2026-02-07.

### Amendment Procedure
Changes to this constitution require explicit approval from the project lead(s). Minor clarifications may be made by the development team, but core principles remain immutable without formal approval.

### Versioning Policy
This constitution follows semantic versioning:
- MAJOR: Backward incompatible governance/principle removals or redefinitions
- MINOR: New principle/section added or materially expanded guidance
- PATCH: Clarifications, wording, typo fixes, non-semantic refinements

### Compliance Review
All specifications, plans, and implementations must be reviewed for constitution compliance before acceptance.

## Version History
- 1.0.0 (2026-02-07): Initial constitution for hackathon todo application project