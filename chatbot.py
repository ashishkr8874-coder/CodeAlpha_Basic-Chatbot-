"""CodeAlpha Task 4: Basic Rule-Based Chatbot."""

def get_bot_reply(message):
    message = message.lower().strip()
    if message in ("hello", "hi", "hey", "hii"):
        return "Hi!"
    elif message in ("how are you", "how are you?"):
        return "I'm fine, thanks!"
    elif message in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye!"
    elif "your name" in message or "who are you" in message:
        return "I am a simple rule-based chatbot."
    elif "help" in message:
        return "You can say hello, ask how I am, or say bye to end the chat."
    else:
        return "Sorry, I don't understand that. Please try another message."

def start_chatbot():
    print("\n========== BASIC CHATBOT ==========")
    print("Bot: Hello! I am your simple chatbot.")
    print("Bot: You can type 'hello', 'how are you', or 'bye'.")
    while True:
        user_message = input("You: ").strip()
        if not user_message:
            print("Bot: Please type a message.")
            continue
        reply = get_bot_reply(user_message)
        print("Bot:", reply)
        if user_message.lower().strip() in ("bye", "goodbye", "exit", "quit"):
            break

if __name__ == "__main__":
    start_chatbot()
