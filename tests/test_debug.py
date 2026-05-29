from openai import OpenAI
import os
import sys

_USE_COLOR = sys.stdout.isatty() and os.getenv("NO_COLOR") is None
_REASONING_COLOR = "\033[90m" if _USE_COLOR else ""
_RESET_COLOR = "\033[0m" if _USE_COLOR else ""

api_key = os.getenv("NVIDIA_NIM_API_KEY", "placeholder_key")

print(f"API Key: {api_key[:20]}...")
print(f"Base URL: https://integrate.api.nvidia.com/v1")

try:
    client = OpenAI(
        base_url="https://integrate.api.nvidia.com/v1",
        api_key=api_key
    )

    print("Client created successfully")
    print("Calling model: z-ai/glm-5.1")
    print("Streaming enabled...")

    completion = client.chat.completions.create(
        model="z-ai/glm-5.1",
        messages=[{"content":"hello","role":"user"}],
        temperature=1,
        top_p=1,
        max_tokens=100,
        stream=False  # Trying non-streaming first
    )

    print("Response received!")
    print(completion.choices[0].message.content)

except Exception as e:
    print(f"ERROR: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
