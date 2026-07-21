import json
import os

# Base directory for database
DB_DIR = "database"

# Ensure the database directory exists
if not os.path.exists(DB_DIR):
    os.makedirs(DB_DIR)

# File paths
FILES = {
    "users": os.path.join(DB_DIR, "users.json"),
    "students": os.path.join(DB_DIR, "students.json"),
    "attendance": os.path.join(DB_DIR, "attendance.json"),
    "announcements": os.path.join(DB_DIR, "announcements.json"),
    "notices": os.path.join(DB_DIR, "notices.json"),
    "history": os.path.join(DB_DIR, "history.json"),
}

def init_db():
    """Initializes the JSON database files if they don't exist."""
    for name, path in FILES.items():
        if not os.path.exists(path):
            with open(path, 'w', encoding='utf-8') as f:
                json.dump([], f, indent=4)

def read_data(table_name):
    """Reads data from a JSON file."""
    path = FILES.get(table_name)
    if not path:
        return []
        
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        # Graceful failure
        return []

def write_data(table_name, data):
    """Writes data to a JSON file."""
    path = FILES.get(table_name)
    if not path:
        return False
        
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        return True
    except Exception as e:
        print(f"Error writing to {table_name}: {e}")
        return False

# Initialize the database when the module is imported
init_db()
