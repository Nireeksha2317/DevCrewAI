import importlib
import json

try:
    genai = importlib.import_module("google.generativeai")
    attrs = [a for a in dir(genai) if not a.startswith("__")]
    print(json.dumps(attrs, indent=2))
    # Inspect responder and GenerativeModel if present
    if hasattr(genai, "responder"):
        print('\n--- responder attrs ---')
        try:
            print(json.dumps([a for a in dir(genai.responder) if not a.startswith("__")], indent=2))
        except Exception as e:
            print('responder inspect error:', e)

    if hasattr(genai, "GenerativeModel"):
        print('\n--- GenerativeModel attrs ---')
        try:
            print(json.dumps([a for a in dir(genai.GenerativeModel) if not a.startswith("__")][:200], indent=2))
        except Exception as e:
            print('GenerativeModel inspect error:', e)
except Exception as e:
    print("ERROR:", e)
