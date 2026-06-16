"""Unit tests for DevCrew AI agent workflow."""

import unittest

from agents.documentation_agent import DocumentationAgent
from agents.developer import DeveloperAgent
from agents.product_manager import ProductManagerAgent
from agents.software_architect import SoftwareArchitectAgent
from agents.tester import TesterAgent
from agents.ui_designer import UIDesignerAgent


class DummyClient:
    def __init__(self, response: str = "DUMMY OUTPUT"):
        self.response = response

    def generate_text(self, *args, **kwargs):
        return self.response

    def generate(self, *args, **kwargs):
        return self.generate_text(*args, **kwargs)


class AgentWorkflowTest(unittest.TestCase):
    """Test the new agent workflow classes with a dummy Gemini client."""

    def test_product_manager_output(self):
        agent = ProductManagerAgent(client=DummyClient("# Product requirements\nSample output"))
        output = agent.generate_requirements("Collaboration AI")
        self.assertIn("Product requirements", output)

    def test_ui_designer_output(self):
        agent = UIDesignerAgent(client=DummyClient("# UI Design\nSample output"))
        output = agent.generate_ui_design("# Requirements")
        self.assertIn("# UI Design", output)

    def test_software_architect_output(self):
        agent = SoftwareArchitectAgent(client=DummyClient("# Architecture\nSample output"))
        output = agent.generate_architecture("# Requirements", "# UI Design")
        self.assertIn("# Architecture", output)

    def test_developer_output(self):
        agent = DeveloperAgent(client=DummyClient("# Development Plan\nSample output"))
        output = agent.generate_development_plan("# Architecture")
        self.assertIn("# Development Plan", output)

    def test_tester_output(self):
        agent = TesterAgent(client=DummyClient("# Test Cases\nSample output"))
        output = agent.generate_test_cases("# Development Plan")
        self.assertIn("# Test Cases", output)

    def test_documentation_output(self):
        agent = DocumentationAgent(client=DummyClient("# README\nSample output"))
        output = agent.generate_documentation(
            "# Requirements",
            "# UI Design",
            "# Architecture",
            "# Development Plan",
            "# Test Cases",
        )
        self.assertIn("# README", output)


if __name__ == "__main__":
    unittest.main()
