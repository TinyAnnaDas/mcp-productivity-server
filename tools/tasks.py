import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

TASKS_FILE = Path("data/tasks.json")


def _load() -> list[dict]:
    if not TASKS_FILE.exists():
        return []
    with open(TASKS_FILE) as f:
        return json.load(f)


def _save(tasks: list[dict]) -> None:
    TASKS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


async def create_task(title: str, description: str = "") -> dict:
    """Create a new task and persist it to local JSON store."""
    tasks = _load()
    task = {
        "id": str(uuid.uuid4()),
        "title": title,
        "description": description,
        "status": "pending",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    tasks.append(task)
    _save(tasks)
    return task


async def list_tasks(status: Literal["pending", "done", "all"] = "all") -> list[dict]:
    """List tasks, optionally filtered by status."""
    tasks = _load()
    if status == "all":
        return tasks
    return [t for t in tasks if t.get("status") == status]
