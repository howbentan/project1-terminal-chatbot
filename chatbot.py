from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

history = []

while True: 
    question = input("You: ")
    if question == "quit":
        break

    

    else:
        history.append({"type": "user_input", "content":[{"type": "text", "text": question}]})
        try: 
            if question == "crash":
                raise Exception("Pretend the internet died")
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

