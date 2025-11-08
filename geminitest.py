from google import genai
import os

# 1. Initialize the Client
# The client automatically picks up the GEMINI_API_KEY from your system environment.
try:
    client = genai.Client()
    print("Gemini Client initialized successfully.")
except Exception as e:
    if "API key" in str(e):
        print("Error: The GEMINI_API_KEY environment variable is not set. Please set it.")
    else:
        print(f"An unexpected error occurred: {e}")
    exit()

# 2. Create the Chat Session
# We use a model that supports multi-turn chat
model = "gemini-2.5-flash"

# The .chats.create() method initiates the stateful conversation.
chat_session = client.chats.create(model=model)

print(f"\n--- Started new chat session with {model} ---")


# --- Turn 1: Introduce a fact ---
prompt_1 = "My favorite color is blue."
print(f"\nUser: {prompt_1}")

# Use chat_session.send_message() to send the message
response_1 = chat_session.send_message(prompt_1)

print(f"Gemini: {response_1.text}")

# --- Turn 2: Test the memory ---
# This prompt relies on the model remembering the previous statement ("blue").
prompt_2 = "What is my favorite color?"
print(f"\nUser: {prompt_2}")

# The model automatically sends the entire conversation history with this request.
response_2 = chat_session.send_message(prompt_2)

print(f"Gemini: {response_2.text}")

# 3. View the Conversation History (Optional)
print("\n--- Full Conversation History ---")
# The chat session object stores the history, which you can retrieve
history = chat_session.get_history()

for message in history:
    # Messages have roles: 'user' for your prompts, 'model' for the AI's response
    role = message.role.capitalize()
    text = message.parts[0].text
    print(f"[{role}]: {text}")

print("---------------------------------")