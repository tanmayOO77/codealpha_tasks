def get_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hi!"
    elif "how are you" in user_input:
        return "I'm fine, thanks!"
    elif "your name" in user_input:
        return "I am a simple chatbot."
    elif "bye" in user_input:
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."


def start_chat():
    print("Welcome to Basic Chatbot!")
    print("Type 'bye' to end the conversation.")

    chatting = True

    while chatting:
        user_input = input("You: ")

        response = get_response(user_input)
        print("Bot:", response)

        if "bye" in user_input.lower():
            chatting = False


start_chat()
