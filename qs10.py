from groq import Groq

client = Groq(api_key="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")
instr = """You are a helpful chatbot"""
prompt = input("Hi, how can I help you today??!")
model = input("Enter the model: ")
temperature = float(input("Enter the required temperature value (eg. llama-3.3-70b-versatile) :"))
response = client.chat.completions.create(
    model,
    temperature,
    messages =[
        {"role":"system", "content": instr},
        {"role":"user", "content": prompt}
    ]
)
print(response.choices[0].message.content)