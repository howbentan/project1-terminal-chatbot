from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

question = "Explain Muay Thai in one sentence."
reply = client.interactions.create(
    model = "gemini-3.5-flash-lite",
    input = question,
)
print(reply.output_text)