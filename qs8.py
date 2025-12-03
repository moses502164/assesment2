from groq import Groq
client=Groq(api_key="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")
prompts=[]
def callapi(prompts,ans):
    response=client.chat.completions.create(
    model="llama-3.3-70b-versatile",
      messages=[{"role": "system","content":f"{prompts}"},
                {"role": "user","content":f"{ans}"}],
    temperature=0.7,
    max_completion_tokens=2500,
    )
    print(response.choices[0].message.content)
    return response.choices[0].message.content

num = int(input("Enter the number of prompts you want to proceed :"))
for i in range(num):
    ans = input("enter your prompt :")
    output = callapi(ans,prompts)
    prompts.append(output)
    print("output", output)
