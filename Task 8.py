print("Hello! I'm ChatBot. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input in ['hi', 'hello', 'hey']:
        print("ChatBot: Hello there! How can I help you today?")
    elif 'name' in user_input:
        print("ChatBot: I'm a simple rule-based chatbot created in Python.")
    elif 'weather' in user_input:
        print("ChatBot: I can't check the weather yet, but it's always sunny in my world!")
    elif 'help' in user_input:
        print("ChatBot: Sure! You can ask me about my name, the weather, or just say hi.")
    elif user_input in ['bye', 'exit', 'quit']:
        print("ChatBot: Goodbye! Have a great day!")
        break
    else:
        print("ChatBot: I'm not sure how to respond to that. Try asking something else.")