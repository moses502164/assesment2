from groq import Groq

client = Groq(api_key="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")

language = input("Select your preferred language :")
text = input("Paste the text for translation :")

response = client.chat.completions.create(
    model = "llama-3.3-70b-versatile",
    temperature = 1,
    messages = [
        {"role":"system", "content": f"You are a translator, translate the user given texts to user preferred {language}"},
        {"role":"user", "content": text}
    ]
)
print(response.choices[0].message.content)