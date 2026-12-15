print("Welcome to Simple AI Chatbot!")
print("Type 'bye' to exit.")

while True:
    user = input("You: ")
    user = user.lower().strip()

    if user == "hello":
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I am fine. How can I help you?")

    elif user == "what is your name":
        print("Bot: I am a simple AI chatbot.")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I do not understand.")
