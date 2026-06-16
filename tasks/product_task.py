"""Product task placeholder.

This module defines the ProductTask used by the product manager agent.
"""

class ProductTask:
    """Represents a product planning task."""

    def __init__(self, idea: str):
        self.idea = idea

    def execute(self) -> str:
        """Return a simple product planning result."""
        return (
            f"Product task for '{self.idea}':\n"
            "- Capture business requirements.\n"
            "- Validate project scope and expected user impact.\n"
            "- Define milestones for MVP delivery."
        )
