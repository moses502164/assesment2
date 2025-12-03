from groq import Groq

client = Groq(api_key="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")

with open("swap.py", "r") as f:
    content = f.read()
    print(content)

syst = """You are going to act as a code fixing tool, find error and return improved version Format the response in a formatted JSON with error list and improved code version in a JSON block."""

response = client.chat.completions.create(
    model = "llama-3.3-70b-versatile",
    temperature = 1,
    messages = [
        {"role":"system", "content":syst},
        {"role":"user", "content": content}
    ]
)
print(response.choices[0].message.content)