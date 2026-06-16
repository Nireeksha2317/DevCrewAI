"""Testing task placeholder.

This module defines the TestingTask used by the tester agent.
"""

class TestingTask:
    """Represents a testing and validation task."""

    def __init__(self, idea: str):
        self.idea = idea

    def execute(self) -> str:
        """Return a simple testing task summary."""
        return (
            f"Testing task for '{self.idea}':\n"
            "- Define test cases for key functionality.\n"
            "- Execute manual and automated test cycles.\n"
            "- Report defects and quality recommendations."
        )
