"""Documentation agent implementation for the agentic workflow."""

from agents.base_agent import BaseAgent


class DocumentationAgent(BaseAgent):
    """Documentation agent that creates a project README from all previous outputs."""

    OUTPUT_PATH = "outputs/project_readme.md"

    def execute(
        self,
        requirements_text: str,
        ui_design_text: str,
        architecture_text: str,
        development_plan_text: str,
        test_cases_text: str,
    ) -> str:
        return self.generate_documentation(
            requirements_text,
            ui_design_text,
            architecture_text,
            development_plan_text,
            test_cases_text,
        )

    def generate_documentation(
        self,
        requirements_text: str,
        ui_design_text: str,
        architecture_text: str,
        development_plan_text: str,
        test_cases_text: str,
    ) -> str:
        inputs = [
            ("Product requirements", requirements_text),
            ("UI design", ui_design_text),
            ("Architecture", architecture_text),
            ("Development plan", development_plan_text),
            ("Test cases", test_cases_text),
        ]

        for name, text in inputs:
            if not text or not text.strip():
                raise ValueError(f"{name} text must be a non-empty string")

        prompt = (
            "You are a technical writer tasked with creating a README for a software project. "
            "Given the product requirements, UI design, architecture plan, development plan, "
            "and test cases, generate a README in Markdown that includes: Project overview, Features, "
            "Setup instructions, and Architecture summary.\n\n"
            "Product requirements:\n"
            f"{requirements_text}\n\n"
            "UI design:\n"
            f"{ui_design_text}\n\n"
            "Architecture:\n"
            f"{architecture_text}\n\n"
            "Development plan:\n"
            f"{development_plan_text}\n\n"
            "Test cases:\n"
            f"{test_cases_text}\n\n"
            "Respond only with the Markdown document."
        )

        output = self._generate(prompt)
        self.save_output(output, self.OUTPUT_PATH)
        return output


__all__ = ["DocumentationAgent"]
