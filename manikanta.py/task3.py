print("🤖 Welcome to Smart Chatbot")
print("Type 'bye' to stop chatting.\n")

user_name = input("Enter your name: ")

print(f"\nHello {user_name}! Nice to meet you.\n")

while True:

    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hi there!")

    elif user_input == "hi":
        print("Bot: Hello! How are you?")

    elif user_input == "how are you":
        print("Bot: I'm doing great! What about you?")

    elif user_input == "i am fine":
        print("Bot: That's nice to hear 😊")


    elif user_input == "i am doing good":
        print("Bot: Awesome! Keep smiling 😄")


    elif user_input == "what is your name":
        print("Bot: My name is SmartBot.")

    elif user_input == "who created you":
        print("Bot: I was created using Python.")

    elif user_input == "what can you do":
        print("Bot: I can chat with you and answer simple questions.")

    elif user_input == "thank you":
        print("Bot: You're welcome!")

    elif user_input == "good morning":
        print("Bot: Good morning! Have a wonderful day ☀")

    elif user_input == "good night":
        print("Bot: Good night! Sweet dreams 🌙")

    elif user_input == "bye":
        print(f"Bot: Goodbye {user_name}! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")