import json
import os

MEMORY_FILE = os.path.join("memory", "memory.json")

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {"history": [], "context": {}}
    
    try:
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        # Return default structure if file is empty or missing
        return {"history": [], "context": {}}

def add_history(entry):
    memory = load_memory()
    memory["history"].append(entry)
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)