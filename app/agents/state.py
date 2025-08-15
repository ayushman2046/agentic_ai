# app/agents/state.py

class AgentState:
    def __init__(self):
        # Dynamic dict storage
        self._state = {}

    def update(self, key, value):
        """Update a specific key in the state."""
        self._state[key] = value

    def get(self, key, default=None):
        """Get value for a specific key in the state."""
        return self._state.get(key, default)

    def get_all(self):
        """Return the entire state dictionary."""
        return self._state

    def __repr__(self):
        return f"AgentState({self._state})"
