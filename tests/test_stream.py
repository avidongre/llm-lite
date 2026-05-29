from openai import OpenAI
import sys
import dotenv

dotenv.load_dotenv()

_USE_COLOR = sys.stdout.isatty() and sys.getenv("NO_COLOR") is None
_REASONING_COLOR = "\033[90m" if _USE_COLOR else ""
_RESET_COLOR = "\033[0m" if _USE_COLOR else ""

api_key = dotenv.get("NVIDIA_API_KEY", api_key)

print("Testing streaming without thinking...")
try:
    client = OpenAI(
        base_url="https://integrate.api.nvidia.com/v1",
        api_key=api_key
    )

    completion = client.chat.completions.create(
        model="z-ai/glm-5.1",
        messages=[{"content":"test","role":"user"}],
        temperature=1,
        top_p=1,
        max_tokens=100,
        stream=True
    )

    for chunk in completion:
        if chunk.choices and len(chunk.choices) > 0 and chunk.choices[0].delta:
            if hasattr(chunk.choices[0].delta, 'content') and chunk.choices[0].delta.content:
                print(chunk.choices[0].delta.content, end="")
    print("\ndone!")

except Exception as e:
    print(f"\nERROR: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*50)
print("Testing with thinking enabled (extra_body)...")
try:
    client = OpenAI(
        base_url="https://integrate.api.nvidia.com/v1",
        api_key=api_key
    )

    completion = client.chat.completions.create(
        model="z-ai/glm-5.1",
        messages=[{"content":"test","role":"user"}],
        temperature=1,
        top_p=1,
        max_tokens=100,
        extra_body={"chat_template_kwargs":{"enable_thinking":True,"clear_thinking":False}},
        stream=True
    )

    for chunk in completion:
        if not getattr(chunk, "choices", None):
            continue
        if len(chunk.choices) == 0 or getattr(chunk.choices[0], "delta", None) is None:
            continue
        delta = chunk.choices[0].delta
        reasoning = getattr(delta, "reasoning_content", None)
        if reasoning:
            print(f"{_REASONING_COLOR}{reasoning}{_RESET_COLOR}", end="")
        if getattr(delta, "content", None) is not None:
            print(delta.content, end="")
    print("\ndone!")

except Exception as e:
    print(f"\nERROR: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
