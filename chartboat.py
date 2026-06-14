from datetime import datetime, date

print("Welcome to the Chatbot!")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    # Greetings
    if user_input in ["hi", "hello", "hey", "hii"]:
        print("Bot: Hello! How can I help you?")

    # Time
    elif "time" in user_input:
        current_time = datetime.now().strftime("%H:%M:%S")
        print("Bot: Current time is", current_time)

    # Date
    elif "date" in user_input:
        print("Bot: Today's date is", date.today())

    # Name
    elif "your name" in user_input:
        print("Bot: I am a Rule-Based Chatbot.")

    # Exit
    elif user_input == "bye":
        print("Bot: Goodbye!")
        break

    # Unknown input
    else:
        print("Bot: Sorry, I don't understand.")