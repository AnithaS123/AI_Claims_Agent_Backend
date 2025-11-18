# memory.py

from collections import defaultdict

# store for all sessions
session_memory = defaultdict(list)

def add_to_memory(session_id, role, content, max_len=10):
    """
    Store short-term messages for a given session.
    Keeps the latest N messages.
    """
    session_memory[session_id].append({"role": role, "content": content})
    session_memory[session_id] = session_memory[session_id][-max_len:]
    
def get_memory(session_id):
    """
    Retrieve recent conversation context for a session.
    """
    return session_memory[session_id]

def clear_memory(session_id):
    """
    Clear memory for a specific session.
    """
    session_memory[session_id] = []
