"""Tester agent implementation for the agentic workflow.

This module generates test cases from the development plan.
"""

from agents.base_agent import BaseAgent


class TesterAgent(BaseAgent):
    """Tester agent that defines test cases and checks."""

    OUTPUT_PATH = "outputs/test_cases.md"

    def execute(self, development_plan_text: str) -> str:
        return self.generate_test_cases(development_plan_text)

    def generate_test_cases(self, development_plan_text: str) -> str:
        if not development_plan_text or not development_plan_text.strip():
            raise ValueError("development_plan_text must be a non-empty string")

        prompt = (
            "You are a QA architect. Given the development plan, generate a test case document "
            "in Markdown that includes Unit tests, Integration tests, Edge cases, Security checks, "
            "and Performance tests. Use headings and bullet lists.\n\n"
            "Development plan:\n"
            f"{development_plan_text}\n\n"
            "Respond only with the Markdown document."
        )

        output = self._generate(prompt)
        self.save_output(output, self.OUTPUT_PATH)
        return output


__all__ = ["TesterAgent"]
