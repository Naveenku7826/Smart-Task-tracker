# Smart Task Tracker

A simple Python project to showcase your skills in clean code, project structure, and practical features. This project allows users to add, view, complete, and delete tasks from a persistent task list stored in a local file.

## Features
- Add new tasks
- List all tasks
- Mark tasks as completed
- Delete tasks
- Persistent storage using a JSON file

## Requirements
- Python 3.7+

## Setup
1. Clone or download this repository.
2. (Optional) Create a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## Usage
Run the main script:
```powershell
python main.py
```

Follow the on-screen menu to manage your tasks.

## File Structure
- `main.py` - Entry point and CLI
- `task_manager.py` - Task management logic
- `tasks.json` - Persistent storage for tasks

---
This project is designed for demonstration purposes and can be extended with more features such as deadlines, priorities, or a GUI.
