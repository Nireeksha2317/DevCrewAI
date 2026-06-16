"""Product manager agent implementation for the agentic workflow.

This module executes the first agent in the multi-agent pipeline.
"""

from agents.base_agent import BaseAgent


class ProductManagerAgent(BaseAgent):
    """Product manager agent that generates requirements and saves them."""

    OUTPUT_PATH = "outputs/requirements.md"

    def execute(self, project_idea: str) -> str:
        return self.generate_requirements(project_idea)

    def generate_requirements(self, project_idea: str) -> str:
        if not project_idea or not project_idea.strip():
            raise ValueError("project_idea must be a non-empty string")

        prompt = (
            f"You are an expert Product Manager. Given a product idea, "
            f"create a detailed product requirements document in Markdown. "
            f"Include the following sections: Product vision, Target users, "
            f"Functional requirements, Non-functional requirements, User stories, "
            f"and MVP scope. Use clear Markdown headings and bullet lists.\n\n"
            f"Project idea: {project_idea}\n\n"
            "Respond only with the Markdown document."
        )

        output = self._generate(prompt)
        self.save_output(output, self.OUTPUT_PATH)
        return output


__all__ = ["ProductManagerAgent"]
