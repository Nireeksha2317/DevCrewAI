import os
import sys
import traceback

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.gemini_config import GeminiClient

try:
    print('Initializing GeminiClient...')
    client = GeminiClient()
    print('Client initialized.')
    response = client.generate_text(
        'Write a short test sentence for Gemini functionality.',
        model='gemini-2.5-flash',
        temperature=0.2,
        max_output_tokens=100,
    )
    print('RESPONSE:')
    print(response)
except Exception as exc:
    print('EXCEPTION:')
    traceback.print_exc()
