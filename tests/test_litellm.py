from openai import OpenAI

client = OpenAI(
    api_key="anything",
    base_url="http://localhost:4000/v1"
)

response = client.chat.completions.create(
    model="bedrock.gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "Write a hello world program in Rust"
        }
    ],
    temperature=0.2
)

print(response.choices[0].message.content)