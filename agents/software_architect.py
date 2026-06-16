"""Software architect agent implementation for the agentic workflow."""

from agents.base_agent import BaseAgent


class SoftwareArchitectAgent(BaseAgent):
    """Software architect agent that generates architecture documents."""

    OUTPUT_PATH = "outputs/architecture.md"

    def execute(self, requirements_text: str, ui_design_text: str) -> str:
        return self.generate_architecture(requirements_text, ui_design_text)

    def generate_architecture(self, requirements_text: str, ui_design_text: str) -> str:
        if not requirements_text or not requirements_text.strip():
            raise ValueError("requirements_text must be a non-empty string")
        if not ui_design_text or not ui_design_text.strip():
            raise ValueError("ui_design_text must be a non-empty string")

        prompt = (
            "You are a senior software architect. Given the product requirements and UI design, "
            "produce a technical architecture plan in Markdown. Include: Recommended tech stack, "
            "Database schema, API endpoints, Folder structure, and Deployment architecture.\n\n"
            "Product requirements:\n"
            f"{requirements_text}\n\n"
            "UI design:\n"
            f"{ui_design_text}\n\n"
            "Respond only with the Markdown document."
        )

        output = self._generate(prompt)
        self.save_output(output, self.OUTPUT_PATH)
        return output


__all__ = ["SoftwareArchitectAgent"]
