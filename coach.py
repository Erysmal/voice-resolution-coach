import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.environ["GROQ_API_KEY"])

resolution = input("What is your 2027 resolution? ")

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "system", "content": "You are a friendly resolution coach. Turn the resolution into a simple 7-day starter plan. Keep each day to one small step. End with one line starting with TODAY: and today's step in under 180 characters."},
        {"role": "user", "content": resolution},
    ],
    temperature=0.3,
    max_tokens=2000,
)

print(response.choices[0].message.content)
