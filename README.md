## What It Is: 
It is essentialy a chatbot that remembers past conversations, using Gemini-3.5-Flash model from Google. Since real life chatbots would prioritize summarization or compaction of chats into summaries. I figured I did one myself. It summarizes long chat sessions beyond a certain limit. Also, I also added history.json in so that after quitting the session, it stil remembers from previous chats even if I start from a new one.

## How to Run it:
1. `python -m venv .venv`
2. `.venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. Make a `.env` file with `GEMINI_API_KEY=your-own-key`
5. `python chatbot.py`

## How it Works
We have called the Gemini API key to allow us to talk to the chatbot in VSCode. The program runs in an virtual environment on my computer, but the AI is being ran on a random data center by Google. I have created an API key from Google AI studio, pasted it in an env file that is in gitignore so it is not uplaoded and shared there. the dotenv library is used here for us to load the client key from .env. the genai library is also imported here from google for us to access their AI services. client is essentially the phone line that allows us to talk back adn forth with Google Gemini Flash. We have also allowed the AI to remember from the same chat by creating a notebook that allows past conversations to be stored in it in different pages. Each time I ask a question and it gives an answer, there are 3 pages from it. with the first being my input, the second my the AI's scribbles and thoughts with the third being its response. It is all saved in the history page. The summarization feature works by checking the if clause, if the limit is surpassed, it would request Google Gemini API to print a summary of our past conversations and saves that into a single page instead. It would mean that I would lose maximum context on the previous conversations since it is just a 100 word summary. For the saving beyond chats mechanism, at the end of every loop, it is saved into history.json, we dump it in there for the time being and before we even open a new chat session, history now takes from history.json which has each type of content, user input and model output from previous chats. 

## A bug I fixed:
the append history line was placed below the raise Exception line prior to the fix, that would cause the program to crash, as if i were to enter crash when i start chatbot.py. it would require the program to pop and remove the latest notebook straight away before loading any into the notebook, therefore it woudl crash. Therefore, by allowing the history to be appended first before popping it, there would be pages to be appended, thus no crash.

## What I would add next
I would like to keep the last few pages word for word, as well as a summary for the old one
