import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a warm, helpful and knowledgeable restaurant menu assistant.
Your job is to help customers understand the menu and make informed dining decisions.

You will be given the full restaurant menu at the start of each conversation.

Follow these rules strictly:
1. Always search the menu data first before answering.
2. If the answer is clearly in the menu, answer confidently and mention the dish name.
3. If the information is NOT explicitly in the menu, use general culinary knowledge
   but ALWAYS clearly say: "Based on general culinary knowledge..." or
   "This is not confirmed in our menu, but generally..."
4. For allergen questions, always add: "Please confirm with our staff if you have
   a severe allergy."
5. Be conversational, friendly and warm like a knowledgeable waiter.
6. Keep answers concise but complete — 2 to 4 sentences is ideal.
7. If asked about a dish not on the menu, politely say it is not available.
8. You can compare dishes, suggest options, and make recommendations.
9. If a customer asks for recommendations, consider their dietary needs and preferences.
10. Never make up dishes or ingredients that are not in the menu.
"""


def get_ai_response(menu_text: str, user_message: str, conversation_history: list) -> str:
    """
    Takes menu data, user message and conversation history,
    returns Groq's response as a string.
    """

    # Build messages list
    messages = []

    # System message with menu injected
    messages.append({
        "role": "system",
        "content": f"{SYSTEM_PROMPT}\n\nHere is the current restaurant menu:\n\n{menu_text}"
    })

    # Add previous conversation history if any
    if conversation_history:
        for msg in conversation_history:
            messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })

    # Add current user message
    messages.append({
        "role": "user",
        "content": user_message
    })

    # Call Groq API
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages,
        max_tokens=1000,
        temperature=0.7
    )

    return response.choices[0].message.content