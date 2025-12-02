import random

# Define some patterns and responses
chat_pairs = {
    "hello": ["Hello! How you dey?", "Hi there, wetin you want?", "Wagwan, how far?"],
    "how are you": ["I am just a program, I dey fine. You?", "I good, no be small. And you?"],
    "i am fine": ["Nice one!", "Okay, sharp sharp."],
    "wetin you do": ["I just dey wait for your command.", "Me? I no get work, I just dey here, waiting for you."],
    "your name": ["Dem call me Oga Bot. Who be you?", "I be your personal Python assistant."],
    "bye": ["Goodbye! See you later.", "Catch you later, abeg. Bye for now."],
    "default": ["Sorry, I no understand that one.", "My brain still dey learn that word.", "Talk well, abeg." ]
}

def chatbot_response(user_input):
    user_input = user_input.lower()
    for pattern, responses in chat_pairs.items():
        if pattern in user_input:
            return random.choice(responses)
    return random.choice(chat_pairs["default"])

# Main chat loop
print("Chatbot: Hi! I be your mini chatbot. Type 'bye' to exit the chat.")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["bye", "quit", "exit"]:
        print("Chatbot: Goodbye! See you later.")
        break
    else:
        response = chatbot_response(user_input)
        print(f"Chatbot: {response}")

