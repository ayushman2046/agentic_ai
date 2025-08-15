# app/tools/base_tool.py

class Tool:
    """Base class for tools."""
    name: str
    description: str

    def run(self, **kwargs):
        """Execute the tool with given arguments."""
        raise NotImplementedError("Tool must implement run() method.")
