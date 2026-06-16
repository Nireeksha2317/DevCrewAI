import importlib
import inspect

try:
    genai = importlib.import_module("google.generativeai")
    sig = inspect.signature(genai.GenerativeModel.generate_content)
    print("GenerativeModel.generate_content signature:", sig)
except Exception as e:
    print("ERROR:", e)
