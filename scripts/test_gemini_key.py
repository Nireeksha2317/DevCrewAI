import os
import sys
import traceback

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.gemini_config import GeminiClient, GeminiConfig


def main():
    config = GeminiConfig()
    print('Gemini config loaded.')
    print('GEMINI_API_KEY configured:', bool(config.api_key))
    if not config.api_key:
        print('ERROR: GEMINI_API_KEY is not set in .env or in environment variables.')
        return

    try:
        client = GeminiClient(api_key=config.api_key, project_id=config.project_id)
        print('GeminiClient initialized successfully.')
    except Exception as exc:
        print('ERROR: Failed to initialize GeminiClient.')
        traceback.print_exc()
        return

    prompt = 'Verify Gemini API key and return a short success message.'
    try:
        result = client.generate_text(
            prompt,
            model='gemini-2.5-flash',
            temperature=0.2,
            max_output_tokens=80,
        )
        print('\nSUCCESS: Gemini generation completed.')
        print('Generated text:')
        print(result)
    except Exception as exc:
        print('\nERROR: Gemini generation failed.')
        traceback.print_exc()


if __name__ == '__main__':
    main()
