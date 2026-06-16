"""Developer agent implementation for the agentic workflow.

This module generates a development plan and creates project folders.
"""

from pathlib import Path

from agents.base_agent import BaseAgent


class DeveloperAgent(BaseAgent):
    """Developer agent that creates a development plan and scaffolds folders."""

    OUTPUT_PATH = "outputs/development_plan.md"
    PROJECT_DIRS = ["generated_project/frontend", "generated_project/backend", "generated_project/database"]

    def execute(self, architecture_text: str) -> str:
        return self.generate_development_plan(architecture_text)

    def generate_development_plan(self, architecture_text: str) -> str:
        if not architecture_text or not architecture_text.strip():
            raise ValueError("architecture_text must be a non-empty string")

        prompt = (
            "You are a lead software engineer. Given the architecture and design, "
            "produce a development plan in Markdown that includes Backend structure, "
            "Frontend structure, API implementation plan, Database models, and Sprint roadmap.\n\n"
            "Architecture:\n"
            f"{architecture_text}\n\n"
            "Respond only with the Markdown document."
        )

        output = self._generate(prompt)
        self._create_project_structure()
        self.save_output(output, self.OUTPUT_PATH)
        return output

    def _create_project_structure(self) -> None:
        for path in self.PROJECT_DIRS:
            Path(path).mkdir(parents=True, exist_ok=True)


__all__ = ["DeveloperAgent"]
