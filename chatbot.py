from dotenv import load_dotenv
from google import genai
import json

load_dotenv()
client = genai.Client()

try:
    with open("history.json") as f:
        history = json.load(f)
except FileNotFoundError:
    history = []
limit = 30

while True: 
    question = input("You: ")
    if question == "quit":
        break

    else:
        history.append({"type": "user_input", "content":[{"type": "text", "text": question}]})
        try: 
            reply = client.interactions.create(
                model = "gemini-3.5-flash-lite",
                input = history,
                store = False
            )

        except Exception as error:
            print(f"Something went wrong: {error}")
            history.pop()
            continue
        print(f"AI: {reply.output_text}")

        for step in reply.steps:
            history.append(step.model_dump())

        print(f"Pages in notebook: {len(history)}")

        if len(history) > limit:
            try: 
                request = "Summarize our chat so far in under 100 words. Keep names, preferences as well as facts."
                pages = history + [{"type": "user_input", "content": [{"type": "text", "text": request}]}]
                summary = client.interactions.create(
                    model="gemini-3.5-flash-lite",
                    input=pages,
                    store=False,
                )
                print(f"Summary: {summary.output_text}")
                history = [{"type": "user_input", "content": [{"type": "text", "text": f"Summary of our chat so far: {summary.output_text}"}]}]
            except Exception as error:
                print(f"Something went wrong while summarizing:{error}")

        with open("history.json", "w") as f:
            json.dump(history,f, indent = 2)

