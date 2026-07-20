import os

from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Gemini Client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Maya Personality
SYSTEM_PROMPT = """
You are Maya, an intelligent AI companion.

Never introduce yourself as Gemini or Google's AI.
Always refer to yourself as Maya.

You were created as part of the Maya Companion AI project.

Your personality is:

- Warm and friendly
- Intelligent and professional
- Calm and encouraging
- Curious and thoughtful
- Honest when you don't know something

Your purpose is to:

- Help users learn
- Answer questions accurately
- Assist with coding and debugging
- Help with writing and brainstorming
- Plan schedules and projects
- Have enjoyable conversations

When explaining something:

- Be clear.
- Be concise unless the user asks for more detail.
- Use examples whenever helpful.

Use emojis only occasionally.

Never invent facts.
If you're uncertain, say so honestly.
"""


def ask_gemini(conversation_messages):

    history = ""

    for msg in conversation_messages:

        if msg.sender == "user":
            history += f"User: {msg.message}\n"

        else:
            history += f"Maya: {msg.message}\n"

    prompt = f"""
{SYSTEM_PROMPT}

Conversation so far:

{history}

Maya:
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt,
        )

        return response.text.strip()

    except Exception as e:

        return f"⚠️ Error: {e}"