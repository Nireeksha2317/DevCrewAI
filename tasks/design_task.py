"""Design task placeholder.

This module defines the DesignTask used by the UI designer agent.
"""

class DesignTask:
    """Represents a UI design task."""

    def __init__(self, idea: str):
        self.idea = idea

    def execute(self) -> str:
        """Return a simple UI design summary."""
        return (
            f"Design task for '{self.idea}':\n"
            "- Sketch user journeys and screens.\n"
            "- Define layout, color palette, and accessibility patterns.\n"
            "- Prepare a design brief for development handoff."
        )
