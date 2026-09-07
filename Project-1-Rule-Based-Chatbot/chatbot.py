print("================================")
print("       AI CHATBOT 🤖")
print("================================")
print("Type 'bye' to exit the chatbot.")
print()

responses = {
    "hello": "Hi! How can I help you?",
    "hi": "Hello! Nice to meet you.",
    "how are you": "I'm doing great! Thanks for asking.",
    "what is your name": "I am a simple rule-based AI chatbot.",
    "what can you do": "I can answer simple predefined questions.",
    "who created you": "I was created as an Artificial Intelligence project.",
    "thank you": "You're welcome!",
    "thanks": "You're welcome!"
}

while True:

    user_input = input("You: ")

    # Input sanitization
    user_input = user_input.lower().strip()

    # Exit command
    if user_input == "bye":
        print("Bot: Goodbye! Have a great day!")
        break

    # Find response
    reply = responses.get(
        user_input,
        "Sorry, I don't understand that."
    )

    print("Bot:", reply)
