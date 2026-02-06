import os
import google.generativeai as genai

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise SystemExit("GEMINI_API_KEY not set")

genai.configure(api_key=api_key)
models = [m.name for m in genai.list_models() if "generateContent" in m.supported_generation_methods]
print("Available models:")
for name in models:
    print(name)
