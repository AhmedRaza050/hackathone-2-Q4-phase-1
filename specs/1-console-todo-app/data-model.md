# Data Model: Console Todo App

**Feature**: Console Todo App
**Date**: 2026-02-06

## Todo Entity

### Fields
- **id**: int - Unique identifier for each todo item (auto-incremented)
- **title**: str - Title/description of the todo item (required, min 1 character)
- **description**: str (optional) - Additional details about the todo item
- **completed**: bool - Status indicating if the task is completed (default: False)
- **created_at**: datetime - Timestamp when the todo was created (auto-set)

### Relationships
- No relationships with other entities (standalone object)

### Validation Rules
- Title must be at least 1 character long
- ID must be unique within the application session
- Completed status can be True or False only

### State Transitions
- New todo: `completed = False` (default)
- Update status: `completed` can transition from False to True or True to False
- Deleted: Removed from in-memory store

### Methods
- `__str__()`: Returns a formatted string representation of the todo
- `to_dict()`: Returns a dictionary representation of the todo
- `from_dict(data)`: Creates a Todo instance from a dictionary