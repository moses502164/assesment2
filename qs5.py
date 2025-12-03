from groq import Groq

client = Groq(api_key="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")
instr = """You are a helpful chatbot you only answer the user with this json format
{
 "heading": "",
 "points": []
}
"""
prompt = input("Hi, how can I help you today??! ")
response = client.chat.completions.create(
    model = "llama-3.3-70b-versatile",
    temperature = 0.5,
    messages =[
        {"role":"system", "content": instr},
        {"role":"user", "content": prompt}
    ]
)
print(response.choices[0].message.content)