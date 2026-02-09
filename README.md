# Console Todo App

A simple command-line Todo application in Python that stores tasks in memory during runtime.

## Features

- Add, View, Update, Delete, and Mark Complete/Incomplete todos
- Menu-driven interface
- In-memory storage during application runtime
- Clean separation of concerns (models, services, CLI)

## Requirements

- Python 3.13 or higher

## Installation

1. Clone or download the repository
2. Navigate to the project directory
3. No additional installation required - pure Python implementation

## Usage

To run the application:

```bash
cd src/cli
python main.py
```

## Running Tests

To run the unit tests:

```bash
# Install pytest if not already installed
pip install pytest

# Run all tests
pytest tests/
```

Or run specific test files:

```bash
# Run model tests
pytest tests/unit/models/

# Run service tests
pytest tests/unit/services/

# Run integration tests
pytest tests/integration/
```

## Architecture

The application follows a clean architecture with separation of concerns:

- `src/models/` - Data models (Todo class)
- `src/services/` - Business logic (TodoService class)
- `src/cli/` - User interface (TodoCLI class)
- `tests/` - Unit and integration tests

## License

This project is open source and available under the MIT License.