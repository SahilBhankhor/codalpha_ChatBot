# Basic Chatbot Project

def chatbot_response(user_input):
    """
    This function returns a reply based on the user's input.
    """
    if user_input.lower() == "hello" or "hi":
        return "Hi!"
    elif user_input.lower() == "how are you":
        return "I'm fine, thanks!"
    elif user_input.lower() == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."

def main():
    """
    Main loop to interact with the user until 'bye' is entered.
    """
    while True:
        user_input = input("You: ")
        reply = chatbot_response(user_input)
        print("Bot:", reply)
        if user_input.lower() == "bye":
            break

# Start the chatbot
if __name__ == "__main__":
    main()
