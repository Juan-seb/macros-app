import os

# Settings requires GEMINI_API_KEY at import time. Use a fake key so tests run
# without a .env file (for example in CI) and never use the real key.
os.environ["GEMINI_API_KEY"] = "test-key"
