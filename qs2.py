from groq import Groq

client = Groq(api_key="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")

def speak(roles, topic, user_input):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.5,
        messages=[
            {"role": "system", "content": f"Act as a {roles} and Explain about {topic} in simple words"},
            {"role": "user", "content": user_input}
        ]
    )
    return response.choices[0].message.content

input1 = input("Enter your role")
input2 = input("Enter the topic")
input3 = input("Enter yout prompt")
output = speak(input1,input2,input3)
print(output)
            





