"""Debugging harness for google.generativeai invocation patterns.

This script attempts multiple ways to construct and call the GenerativeModel
API and prints detailed exceptions to help adapt the client wrapper.

Usage: python scripts/debug_genai_call.py
"""

import os
import importlib
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

print("GEMINI_API_KEY set?", bool(API_KEY))

try:
    genai = importlib.import_module("google.generativeai")
    print("Imported google.generativeai")
    print("Top-level attrs:", [a for a in dir(genai) if not a.startswith('__')])

    if API_KEY:
        try:
            print("Configuring SDK with provided API key...")
            genai.configure(api_key=API_KEY)
            print("Configured.")
        except Exception as e:
            print("configure() raised:", e)

    # Try get_model
    try:
        print('\nTrying get_model("gemini-2.5-flash")...')
        gm = genai.get_model("gemini-2.5-flash")
        print('get_model returned type:', type(gm))
        try:
            print('get_model dir:', [a for a in dir(gm) if not a.startswith('__')][:200])
        except Exception as e:
            print('dir(get_model) error:', e)
    except Exception as e:
        print('get_model raised:', e)
        gm = None

    # Try constructing GenerativeModel
    try:
        print('\nTrying GenerativeModel("gemini-2.5-flash")...')
        gm_instance = genai.GenerativeModel("gemini-2.5-flash")
        print('GenerativeModel instance type:', type(gm_instance))
        print('GenerativeModel attrs:', [a for a in dir(gm_instance) if not a.startswith('__')])
    except Exception as e:
        print('GenerativeModel(...) raised:', e)
        gm_instance = None

    # If we have either object with generate_content, attempt to call it
    target = gm_instance or gm
    if target is not None:
        if hasattr(target, 'generate_content'):
            import inspect
            try:
                sig = inspect.signature(target.generate_content)
                print('\nGenerativeModel.generate_content signature:', sig)
            except Exception as e:
                print('Failed to inspect signature:', e)

            print('\nFound generate_content on target. Attempting different call forms...')
            call_forms = [
                {'prompt': 'Hello from DevCrew AI'},
                {'input': 'Hello from DevCrew AI'},
                {'text': 'Hello from DevCrew AI'},
                {'messages': [{'content': 'Hello from DevCrew AI'}]},
            ]
            for kwargs in call_forms:
                try:
                    print('Trying kwargs:', kwargs)
                    resp = target.generate_content(**kwargs)
                    print('Call succeeded. Response type:', type(resp))
                    try:
                        print('Response keys (if dict):', list(resp.keys())[:20])
                    except Exception:
                        pass
                    break
                except Exception as e:
                    print('Call with', kwargs, 'raised:', e)

            # Try positional contents form
            try:
                print('\nTrying positional contents form (parts payload)...')
                contents = [{"parts": [{"text": "Hello from DevCrew AI"}]}]
                resp = target.generate_content(contents)
                print('Positional call succeeded. Response type:', type(resp))
                try:
                    print('Response dir:', [a for a in dir(resp) if not a.startswith('__')])
                except Exception as e:
                    print('Failed to list response attrs:', e)

                # Attempt to read common fields
                try:
                    if hasattr(resp, 'generations'):
                        print('Generations:', resp.generations)
                    if hasattr(resp, 'candidates'):
                        print('Candidates:', resp.candidates)
                except Exception as e:
                    print('Failed to inspect response content:', e)

            except Exception as e:
                print('Positional contents call raised:', e)
        else:
            print('Target does not have generate_content')

except Exception as e:
    print('Failed to import or inspect google.generativeai:', e)

print('\nDebug complete.')
