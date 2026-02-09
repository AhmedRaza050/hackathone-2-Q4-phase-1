from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Todo:
    """
    Represents a todo item with id, title, description, completion status, and creation timestamp.
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """Set the creation timestamp if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()

    def __str__(self):
        """Return a formatted string representation of the todo."""
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}. {self.title} - {self.description or 'No description'}"

    def to_dict(self):
        """Return a dictionary representation of the todo."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat()
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Todo instance from a dictionary."""
        return cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description"),
            completed=data.get("completed", False),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.now()
        )