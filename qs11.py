from groq import Groq

client = Groq(api_key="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")
prompt = input("what topic is on your mind today")
length = input("What is you preferred length (eg. short, medium, long)? :")
response = client.chat.completions.create(
    model = "llama-3.3-70b-versatile",
    temperature = 0.5,
    messages =[
        {"role":"system", "content": f"You are a notes generator, generate notes on preferred size of {length} from user given topic"},
        {"role":"user", "content": prompt}
    ]
)
output = (response.choices[0].message.content)
print(output)

with open("clone2.txt", 'w') as f:
    f.write(output)