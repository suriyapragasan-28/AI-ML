
responses = {
    "hello": "Hi! Welcome.",
    "hi": "Hello! How are you?",
    "name": "I am Python Chatbot.",
    "python": "Python is a programming language.",
    "help": "How can I help you?"
}

history = []

print("Chatbot Started! Type bye to exit.")

while True:
    user = input("You: ").lower().strip()

    history.append({"role": "user", "content": user})

    if user == "bye":
        print("Bot: Goodbye!")
        break

    reply = "Sorry, I don't understand."

    for key, value in responses.items():
        if key in user:
            reply = value
            break

    print("Bot:", reply)

    history.append({"role": "bot", "content": reply})

print("\nConversation History:")
for chat in history:
    print(chat)
