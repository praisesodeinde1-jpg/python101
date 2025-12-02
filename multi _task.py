import random

# Define conversation pairs in multiple languages
# Keywords are in lowercase for easier matching
chat_data = {
    # English
    "hello": ["Hello! How can I help you today?", "Hi there!", "Greetings! What do you need?"],
    "how are you": ["I'm just a program, I'm doing well. Thanks for asking!", "I dey fine sha, wetin sup?"],
    "your name": ["You can call me Multi-Bot. I sabi plenty language.", "I don't have a name, I am a bot."],
    "bye": ["Goodbye! Have a great day.", "See you later, take care."],
    
    # Pidgin
    "how you dey": ["I dey fine, thanks for asking.", "I good, no be small. You nko?"],
    "wetin you want": ["I just dey wait for your command.", "Me? I no get work, I just dey here, waiting for you."],
    "which language you sabi": ["I sabi small small English, Pidgin, Yoruba, and Edo.", "Plenty language dey my head o, talk to me."],

    # Yoruba (using simple phonetics for text input)
    "bawo ni": ["Mo wa pelu alaafia. Kini need yin?", "Alaafia ni. E kale o."],
    "kini oruko e": ["Orukọ mi je Multi-Bot. Tani iwo?", "Emi ko ni orukọ, mo je bot."],
    "o da bo": ["O da bo na. Ma ri e nigba miran.", "Goodbye, take care."],

    # Edo (using simple phonetics for text input)
    "koyo": ["Ma ghi gha dede. Vbo owie khere?", "I fine. How your day go?"],
    "vbo esan": ["I fine. Nothing dey do me.", "All good."],
    "osaemen": ["Yes, my brain fit understand small Edo.", "Edo language sha, I dey try am!"],

    # Default/Unknown phrases
    "default": ["Sorry, I don't understand that.", "My brain still dey learn that word.", "Talk well, abeg.", "Emi ko ye eyun so." ]
}

def get_response(user_input):
    user_input = user_input.lower()
    for pattern in chat_data:
        # Check if the user's input contains any of the defined patterns
        if pattern in user_input:
            return random.choice(chat_data[pattern])
    # If no pattern matches, return a random default response
    return random.choice(chat_data["default"])

# Main chat loop
print("Multi-Bot: Hi! I can speak English, Pidgin, Yoruba, and Edo. Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["bye", "quit", "exit", "o da bo", "osuobo"]:
        print("Multi-Bot: Goodbye! See you later.")
        break
    else:
        response = get_response(user_input)
        print(f"Multi-Bot: {response}")
