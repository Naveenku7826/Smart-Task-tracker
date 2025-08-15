import json
import os
from typing import List, Dict

TASKS_FILE = 'tasks.json'

def load_tasks() -> List[Dict]:
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, 'r') as f:
        return json.load(f)

def save_tasks(tasks: List[Dict]):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

def add_task(description: str):
    tasks = load_tasks()
    tasks.append({'description': description, 'completed': False})
    save_tasks(tasks)

def list_tasks() -> List[Dict]:
    return load_tasks()

def complete_task(index: int) -> bool:
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks[index]['completed'] = True
        save_tasks(tasks)
        return True
    return False

def delete_task(index: int) -> bool:
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
        return True
    return False
