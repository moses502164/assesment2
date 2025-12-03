from groq import Groq

client = Groq(api_key= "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")

text = input("Enter your text :")
count = len(text)
print(count)

syst = """Make summarry for the given text for half of the length"""

response = client.chat.completions.create(
    model = "llama-3.3-70b-versatile",
    temperature = 1,
    messages = [
        {"role":"system", "content": syst},
        {"role":"user", "content": text}
    ]
)
print(response.choices[0].message.content)

# The Lion King is a timeless tale of love, loss, and redemption, set in the majestic savannas of Africa. The story begins with the birth of Simba, a young lion cub, to King Mufasa and Queen Sarabi. Mufasa, the mighty and just ruler of the Pride Lands, presents Simba to the gathered animals, and Rafiki, a wise old mandrill, anoints the cub with a special blessing. As Simba grows up, Mufasa teaches him about the responsibilities of being a king and the delicate balance of the Circle of Life, which connects all living things in the Pride Lands. However, Mufasa's brother Scar, who was next in line to the throne before Simba's birth, grows increasingly resentful and plots to overthrow Mufasa and take the throne for himself.
