import datetime

# Save chat history
def save_history(user_msg, bot_msg):
    with open("chat_history.txt", "a") as file:
        file.write(f"You: {user_msg}\n")
        file.write(f"Bot: {bot_msg}\n\n")

# Calculator function
def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Invalid calculation"

# Help menu
def show_help():
    print("""
I can do these things:
1. Greetings (hi, hello)
2. Tell date and time
3. Solve calculations (example: 10+5)
4. Answer basic questions
5. Mood support (sad, happy)
6. Save chat history
7. Type 'bye' to exit
""")

# Main chatbot
def chatbot():
    print("===================================")
    print("        SMART AI CHATBOT")
    print("===================================")

    name = input("Enter your name: ")
    print(f"Hello {name}! Type 'help' to know what I can do.\n")

    while True:
        user = input("You: ").lower()

        # Greetings
        if user in ["hi", "hello", "hey"]:
            bot = "Hello! Nice talking with you."

        # Time
        elif "time" in user:
            bot = "Current time is " + datetime.datetime.now().strftime("%H:%M:%S")

        # Date
        elif "date" in user:
            bot = "Today's date is " + datetime.datetime.now().strftime("%d-%m-%Y")

        # Calculator
        elif any(op in user for op in ["+", "-", "*", "/"]):
            bot = "Answer = " + str(calculator(user))

        # FAQ
        elif "what is python" in user:
            bot = "Python is a popular programming language."

        elif "what is ai" in user:
            bot = "AI means Artificial Intelligence."

        elif "who made you" in user:
            bot = "I was created by a developer using Python."

        # Mood detection
        elif "sad" in user:
            bot = "Tough days happen. Keep going and focus on what matters."

        elif "happy" in user:
            bot = "That's great. Keep the positive energy going."

        # Help
        elif user == "help":
            show_help()
            continue

        # Exit
        elif user == "bye":
            bot = "Goodbye! Chat history saved."
            print("Bot:", bot)
            save_history(user, bot)
            break

        # Unknown
        else:
            bot = "Sorry, I don't understand that."

        print("Bot:", bot)

        # Save conversation
        save_history(user, bot)

# Run chatbot
chatbot()