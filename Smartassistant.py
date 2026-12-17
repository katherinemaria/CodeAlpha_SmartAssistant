import random
from datetime import datetime
print("=" * 40)
print("  SMART PERSONAL ASSISTANT")
print("=" * 40)
name=input("Enter your name: ").strip().title()
print(f"\nHello{name}! Welcome to Smart Assistant.")
print("Type 'help' to see commands.")
jokes = ["why did the computer go to the doctor? It had a virus!",
         "why was the math book sad? It had too many problems!",
         "What do computers eat? Microchips!"]
while True:
    user=input("\nYou: ").strip().lower()
    user=user.replace("?","")
    if user == "hello" or user == "hi":
        print(f"Bot:Hello{name}!How are you?")
    elif user == "how are you":
        print("Bot:I am doing great! Thanks for asking.")
    elif user == "time":
        now = datetime.now()
        print("Bot:Current time:",now.strftime("%I:%M %p"))
    elif user == "date":
        today = datetime.now()
        print("Bot:Today's date:",today.strftime("%d-%m-%Y"))
    elif user == "joke":
        print("Bot:",random.choice(jokes))
    elif user == "help":
        print(""" Avalaible Commands:
        hello - Greeting
        how are you - Ask about bot
        time - Show current time
        date - Show today's data
        joke - Tell a joke
        help - Show commands
        bye - Exit chatbot
        """)
    elif user == "bye":
        print(f"Bot: Goodbye{name}! Have a great day!")
        break
    else:
        print("Bot:Sorry, I don't understand that.")
        print("Type 'help' to see available commands.")