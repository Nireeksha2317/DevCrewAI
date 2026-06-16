# DevCrew AI - Multi-Agent Software Development Company Simulator

A Python-based simulator for agentic software development using CrewAI, Gemini API, and Streamlit.

## Project structure

- `app.py`: Streamlit application entry point.
- `.env`: Environment variables for Gemini API configuration.
- `requirements.txt`: Python dependencies.
- `agents/`: Placeholder agent classes for product management, UI design, development, and testing.
- `tasks/`: Task classes representing work items for each agent.
- `outputs/`: Example markdown output files for generated deliverables.
- `utils/`: Shared helpers and Gemini API configuration.
- `tests/`: Basic unit test coverage for agent placeholders.

## Setup

1. Create a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Add `GEMINI_API_KEY` to `.env`.
4. Run the app: `streamlit run app.py`

## Integration test (Gemini)

To verify the Product Manager agent can call Gemini end-to-end, run the
integration script from the project root. This will load the `.env`
file and attempt a generation using the configured API key.

```powershell
python scripts/test_gemini.py "Build an E-commerce Platform"
```

If the script fails, it prints diagnostic information about the
installed `google-generativeai` module and common checks to perform.

## Notes

This starter project is designed with clean architecture in mind and is ready to extend with real Gemini API calls and CrewAI coordination logic.
