responses = {
    "hi": "Hello, how can I help you today ?",
    "hello": "Hi, how can I assist you ?",
    "hey": "Hi, what can I do for you ?",

    "how are you": "I am doing well, thank you. How are you ?",
    "i am fine": "Glad to hear that.",
    "i am not fine": "I am sorry to hear that. I hope things get better.",

    "what is your name": "I am a rule-based AI chatbot created by Shams Ur Rehman.",
    "who created you": "I was created by Shams Ur Rehman.",

    "thank you": "You are welcome",
    "thanks": "No problem",

    "bye": "Goodbye, have a nice day",
    "good night": "Good night, take care",
    "good morning": "Good morning, have a productive day",
    "good evening": "Good evening",

    "what are you doing": "I am here to assist you",
    "can you help me": "Yes, I will try my best to help you",
    "help": "I can answer greetings and simple questions. Try 'hello' or 'how are you'",

    "what is ai": "AI stands for Artificial Intelligence. It allows machines to perform tasks that normally require human intelligence",
    "what can you do": "I can respond to simple questions and have basic conversations",

    "tell me a joke": "My university teacher is doing his MS in the same university while also teaching us. hahahaha"
}

while True:
    user_input = input("You: ").lower().strip()

    if user_input == "exit":
        print("Bot: Goodbye. Session ended.")
        break

    reply = None

    # Exact match first
    if user_input in responses:
        reply = responses[user_input]

    # Keyword matching
    elif "hello" in user_input or "hi" in user_input or "hey" in user_input:
        reply = responses["hello"]

    elif "name" in user_input:
        reply = responses["what is your name"]

    elif "bye" in user_input:
        reply = responses["bye"]

    elif "help" in user_input:
        reply = responses["help"]

    else:
        reply = "I am sorry, I did not understand your request. Please rephrase."

    print("Bot:", reply)