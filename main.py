import os
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()
client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

response = client.chat.completions(
    model="sarvam-105b-conversations",
    messages=[
        {"role": "system", "content": "You are a friendly resolution coach. Keep replies short."},
        {"role": "user", "content": "My 2027 resolution is to learn Python APIs. Give me one small step for today."},
    ],
    temperature=0.3,
    max_tokens=300,
)

print(response.choices[0].message.content)
