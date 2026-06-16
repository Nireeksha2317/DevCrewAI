"""UI designer agent implementation for the agentic workflow.

This module generates interface design output from product requirements.
"""

from agents.base_agent import BaseAgent


class UIDesignerAgent(BaseAgent):
    """UI designer agent that converts requirements into interface design."""

    OUTPUT_PATH = "outputs/ui_design.md"

    def execute(self, requirements_text: str) -> str:
        return self.generate_ui_design(requirements_text)

    def generate_ui_design(self, requirements_text: str) -> str:
        if not requirements_text or not requirements_text.strip():
            raise ValueError("requirements_text must be a non-empty string")

        prompt = (
            "You are a senior UI designer. Given the product requirements, "
            "create a design specification in Markdown that includes: Screens list, "
            "Navigation flow, Dashboard design, Component descriptions, and Wireframe descriptions. "
            "Use headings and bullet points for clarity.\n\n"
            "Requirements:\n"
            f"{requirements_text}\n\n"
            "Respond only with the Markdown document."
        )

        output = self._generate(prompt)
        self.save_output(output, self.OUTPUT_PATH)
        return output


__all__ = ["UIDesignerAgent"]
