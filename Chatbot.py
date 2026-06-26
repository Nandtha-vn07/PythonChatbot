def get_response(user_input):
    user_input = user_input.lower().strip()

    if user_input == "hello":
        return "Hi! Nice to meet you."

    elif user_input == "hi":
        return "Hello! How can I help you today?"

    elif user_input == "hey":
        return "Hey! What's up?"

    elif user_input == "how are you":
        return "I'm fine, thanks! How about you?"

    elif user_input == "i am fine":
        return "That's great to hear!"

    elif user_input == "what is your name":
        return "I'm a simple Python chatbot."

    elif user_input == "who created you":
        return "I was created using Python."

    elif user_input == "thank you":
        return "You're welcome!"

    elif user_input == "thanks":
        return "Happy to help!"

    elif user_input == "good morning":
        return "Good morning! Have a wonderful day."

    elif user_input == "good afternoon":
        return "Good afternoon!"

    elif user_input == "good evening":
        return "Good evening!"

    elif user_input == "help":
        return "You can greet me, ask how I am, ask my name, or say bye."

    elif user_input == "bye":
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand that. Try saying 'hello' or 'help'."


def chatbot():
    print("=" * 40)
    print("      Welcome to Python Chatbot")
    print("Type 'bye' to exit the chat.")
    print("=" * 40)

    while True:
        user = input("You: ")

        response = get_response(user)
        print("Bot:", response)

        if user.lower().strip() == "bye":
            break


chatbot()