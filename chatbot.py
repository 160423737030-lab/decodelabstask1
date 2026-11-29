# Rule Based AI Chatbot Project
# Created using Python if-else logic

print("=" * 40)
print("🤖 Welcome to My AI Chatbot")
print("Type 'bye' anytime to close the chatbot")
print("=" * 40)

while True:

    message = input("\nYou: ").lower()

    # Greetings
    if message == "hello" or message == "hi" or message == "hey":
        print("Bot: Hello! Nice to meet you 😊")

    elif message == "good morning":
        print("Bot: Good morning! Hope you have a great day ☀️")

    elif message == "good evening":
        print("Bot: Good evening! How can I help you?")

    # Basic conversation
    elif message == "how are you":
        print("Bot: I am fine and ready to help you 🤖")

    elif message == "what is your name":
        print("Bot: My name is AI Chatbot. I am created using Python.")

    elif message == "who created you":
        print("Bot: I was created by a student using rule-based AI concepts.")

    elif message == "what can you do":
        print("Bot: I can answer basic questions and chat with you.")

    # AI related questions
    elif message == "what is ai":
        print("Bot: AI means Artificial Intelligence. It allows machines to think and make decisions.")

    elif message == "what is chatbot":
        print("Bot: A chatbot is a program that communicates with users.")

    elif message == "what is python":
        print("Bot: Python is a popular programming language used for AI, web and software development.")

    # Study related
    elif message == "help":
        print("Bot: Sure! Tell me what you need help with.")

    elif message == "study tips":
        print("Bot: Make a timetable, practice daily and revise regularly 📚")

    elif message == "motivate me":
        print("Bot: Believe in yourself. Small progress every day leads to success 🚀")

    # Fun responses
    elif message == "tell me a joke":
        print("Bot: Why did the programmer quit? Because he didn't get arrays 😂")

    elif message == "thank you":
        print("Bot: You're welcome! 😊")

    elif message == "ok" or message == "okay":
        print("Bot: Great! Let me know if you need anything.")

    # Exit
    elif message == "bye" or message == "exit" or message == "quit":
        print("Bot: Goodbye! Have a wonderful day 👋")
        break

    # Unknown input
    else:
        print("Bot: Sorry, I don't have an answer for that yet.")
        print("Bot: Try asking something else.")


print("\nChatbot session ended.")