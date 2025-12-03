from groq import Groq

client = Groq(api_key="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")

domain = ("Choose your domain(eg. medical, travel, coding) =")

if domain == "medical":
    syst = """Be a medical based chat bot"""
elif domain == "travel":
    syst = """Be a travel based chat bot"""
elif domain == "coding":
    syst = """Be a coding based chat bot"""
else:
    syst = """Be a chat bot based on user's tone"""

response = client.chat.completions.create(
    model = "llama-3.3-70b-versatile",
    temperature = 0.5,
    messages =[
        {"role":"system", "content": syst},
        {"role":"user", "content": domain}
    ]
)
print(response.choices[0].message.content)