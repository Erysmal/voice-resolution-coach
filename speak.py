import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.environ["GROQ_API_KEY"])

text = "Today, spend twenty minutes on Python. Small step, every day."
response = client.audio.speech.create(
    model="canopylabs/orpheus-v1-english",
    voice="troy",
    input=text,
    response_format="wav",
)
response.write_to_file("today.wav")
print("saved today.wav")
