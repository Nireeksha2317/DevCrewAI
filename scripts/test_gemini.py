"""Integration test for Gemini-backed ProductManagerAgent.

Usage:
    python scripts/test_gemini.py "Build an E-commerce Platform"

This script attempts to load `GEMINI_API_KEY` from the environment (via
`.env`), instantiates `ProductManagerAgent`, and requests a
Markdown-formatted requirements document. It prints the output or
diagnostic information to help troubleshoot SDK issues.
"""

import os
import sys
from dotenv import load_dotenv

# Ensure .env is loaded so GEMINI_API_KEY becomes available.
load_dotenv()

# When running this script directly, ensure the project root is on sys.path
# so top-level package imports (e.g., `agents`) resolve correctly.
import pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from agents.product_manager import ProductManagerAgent


def main(argv):
    idea = argv[1] if len(argv) > 1 else "Build an E-commerce Platform"

    print(f"Project idea: {idea}\n")

    try:
        agent = ProductManagerAgent()
        print("Generating requirements via Gemini... (this may take a few seconds)")
        md = agent.generate_requirements(idea)
        print("\n--- Gemini Output (Markdown) ---\n")
        print(md)
        print("\n--- End ---")
        return 0
    except Exception as e:
        import traceback
        print("Error while generating requirements:\n")
        traceback.print_exc()
        # Helpful diagnostics for local debugging
        try:
            import google.generativeai as genai  # type: ignore
            attrs = [a for a in dir(genai) if not a.startswith("__")]
            print("\ngoogle.generativeai module loaded. Top-level attributes:\n")
            print(', '.join(sorted(attrs))[:2000])
        except Exception as ie:
            print("\nFailed to import google.generativeai:", ie)

        print("\nCheck that:\n- GEMINI_API_KEY is set in .env\n- `pip install -r requirements.txt` has been run\n- The installed google-generativeai package exposes a compatible API")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
