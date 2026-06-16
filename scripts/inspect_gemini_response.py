import os
import sys
import traceback

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('GEMINI_API_KEY')

if not API_KEY:
    print('GEMINI_API_KEY not set')
    sys.exit(1)

try:
    genai.configure(api_key=API_KEY)
    model_obj = genai.GenerativeModel('gemini-2.5-flash')
    prompt = 'Verify Gemini API key and return a short success message.'
    contents = [{'parts': [{'text': prompt}]}]
    resp = model_obj.generate_content(contents)
    print('Response type:', type(resp))
    print('Response dir:', [a for a in dir(resp) if not a.startswith('__')])
    print('Response repr:')
    print(repr(resp))
    print('\nResponse as dict (if supported):')
    try:
        print(resp.to_dict())
    except Exception as e:
        print('to_dict error:', e)
    print('\nResponse fields:')
    try:
        for field in getattr(resp, 'DESCRIPTOR').fields:
            name = field.name
            print(name, '=', getattr(resp, name))
    except Exception as e:
        print('descriptor error:', e)
except Exception:
    traceback.print_exc()
