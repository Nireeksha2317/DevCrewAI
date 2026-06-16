"""Main Streamlit entry point for the DevCrew AI software development simulator."""

from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from agents.documentation_agent import DocumentationAgent
from agents.developer import DeveloperAgent
from agents.product_manager import ProductManagerAgent
from agents.software_architect import SoftwareArchitectAgent
from agents.tester import TesterAgent
from agents.ui_designer import UIDesignerAgent
from utils.gemini_config import GeminiConfig
from utils.helpers import read_text_from_file

# Load environment variables from .env at application start.
load_dotenv()

OUTPUT_DIR = Path("outputs")
GENERATED_PROJECT_DIR = Path("generated_project")


def ensure_project_directories():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for subdir in ("frontend", "backend", "database"):
        (GENERATED_PROJECT_DIR / subdir).mkdir(parents=True, exist_ok=True)


def display_output_file(file_path: Path, title: str):
    if file_path.exists():
        st.subheader(title)
        st.markdown(read_text_from_file(file_path))
    else:
        st.warning(f"Expected output file not found: {file_path}")


def main():
    """Render the Streamlit interface for the agentic simulator."""
    st.set_page_config(page_title="DevCrew AI", layout="wide")
    st.title("DevCrew AI - Multi-Agent Software Development Company Simulator")
    st.write(
        "Use the multi-agent workflow to build products, design UIs, author architecture, execute development planning, define test cases, and generate project documentation."
    )

    idea = st.text_input("Software idea or product concept", "AI-powered team collaboration platform")
    generate = st.button("Generate Development Plan")

    gemini_config = GeminiConfig()
    if not gemini_config.is_configured():
        st.warning("GEMINI_API_KEY is not configured. Please set it in your .env file.")

    if generate:
        if not idea or not idea.strip():
            st.error("Please enter a non-empty software idea before generating outputs.")
            return

        if not gemini_config.is_configured():
            st.error("Cannot run agents without GEMINI_API_KEY configured.")
            return

        try:
            product_manager = ProductManagerAgent()
            ui_designer = UIDesignerAgent()
            architect = SoftwareArchitectAgent()
            developer = DeveloperAgent()
            tester = TesterAgent()
            documentation_agent = DocumentationAgent()
        except ImportError as e:
            st.error(f"Dependency error: {e}")
            return
        except ValueError as e:
            st.error(f"Configuration error: {e}")
            return

        ensure_project_directories()

        product_status = st.empty()
        ui_status = st.empty()
        arch_status = st.empty()
        dev_status = st.empty()
        test_status = st.empty()
        doc_status = st.empty()

        try:
            product_status.info("Product Manager Working...")
            requirements_md = product_manager.generate_requirements(idea)
            product_status.success("Product Manager complete.")

            ui_status.info("UI Designer Working...")
            ui_design_md = ui_designer.generate_ui_design(requirements_md)
            ui_status.success("UI Designer complete.")

            arch_status.info("Architect Working...")
            architecture_md = architect.generate_architecture(requirements_md, ui_design_md)
            arch_status.success("Architect complete.")

            dev_status.info("Developer Working...")
            development_plan_md = developer.generate_development_plan(architecture_md)
            dev_status.success("Developer complete.")

            test_status.info("Tester Working...")
            test_cases_md = tester.generate_test_cases(development_plan_md)
            test_status.success("Tester complete.")

            doc_status.info("Documentation Working...")
            project_readme_md = documentation_agent.generate_documentation(
                requirements_md,
                ui_design_md,
                architecture_md,
                development_plan_md,
                test_cases_md,
            )
            doc_status.success("Documentation complete.")

            st.success("All agents completed successfully.")

            display_output_file(OUTPUT_DIR / "requirements.md", "Requirements")
            display_output_file(OUTPUT_DIR / "ui_design.md", "UI Design")
            display_output_file(OUTPUT_DIR / "architecture.md", "Architecture")
            display_output_file(OUTPUT_DIR / "development_plan.md", "Development Plan")
            display_output_file(OUTPUT_DIR / "test_cases.md", "Test Cases")
            display_output_file(OUTPUT_DIR / "project_readme.md", "Project README")

            st.write("### Generated project structure")
            st.write(
                f"- {GENERATED_PROJECT_DIR / 'frontend'}\n- {GENERATED_PROJECT_DIR / 'backend'}\n- {GENERATED_PROJECT_DIR / 'database'}"
            )
        except Exception as exc:
            st.error(f"Agent workflow failed: {exc}")
            st.exception(exc)


if __name__ == "__main__":
    main()
