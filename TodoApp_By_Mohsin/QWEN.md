# Qwen Prompt Templates and Usage

## Overview
This file contains Qwen prompt templates and usage instructions for the Todo Evolution project.

## Project Context
Todo Evolution is an in-memory Python console todo application developed using 100% agentic development with Qwen + Spec-Kit Plus. The project follows the Spec-Kit Plus workflow: Specify → Plan → Tasks → Implement.

## Key Requirements
- Python 3.13+ with standard library only (no external dependencies)
- In-memory storage (no persistence)
- REPL-style command-line interface
- Five core features: Add, List, Update, Delete, Mark Complete/Toggle

## Development Workflow
1. Specify: Create feature specification document
2. Plan: Generate technical implementation plan
3. Tasks: Break down plan into actionable tasks
4. Implement: Execute tasks following the defined architecture

## Architecture Components
- Task dataclass: Defines the structure of a todo item
- InMemoryTodoStore: Handles all data operations
- CLI handler: Parses commands and manages the REPL loop
- Main entry point: Orchestrates the application

## Coding Standards
- Type hints everywhere
- Google-style docstrings
- PEP 8 compliance with snake_case naming
- Clean error handling without stack traces