print("Simple Chatbot")
print("Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input == "bye":
        print("Bot: Goodbye!")
        break
    elif user_input == "hello":
        print("Bot: Hi! How are you?")
    elif user_input == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")
    elif user_input == "what is your name":
        print("Bot: My name is PythonBot.")
    else:
        print("Bot: Sorry, I don't understand.")