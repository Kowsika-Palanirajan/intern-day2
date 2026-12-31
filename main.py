
import json
import csv
import os
from dotenv import load_dotenv

load_dotenv()
BOT_NAME = os.getenv("BOT_NAME", "MyChatBot")


class ChatBot:
    def __init__(self):
        self.history = []

    def get_reply(self, message):
        message = message.lower()

        if "hello" in message or "hi" in message:
            return "Hello! Welcome!"

        elif "name" in message:
            return "My name is " + BOT_NAME

        elif "python" in message:
            return "Python is a popular programming language."

        elif "how are you" in message:
            return "I am fine. Thank you!"

        elif "bye" in message:
            return "Goodbye! Have a nice day!"

        else:
            return "Sorry, I don't understand."

    def save_history(self):
        with open("chat_history.json", "w") as file:
            json.dump(self.history, file, indent=4)
        print("Chat history saved!")

    def load_history(self):
        try:
            with open("chat_history.json", "r") as file:
                self.history = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            self.history = []


def read_students():
    try:
        with open("students.csv", "r") as file:
            reader = csv.DictReader(file)
            marks = [int(row["marks"]) for row in reader]

        if marks:
            print("\nStudent Mark Statistics")
            print("Average:", sum(marks) / len(marks))
            print("Highest:", max(marks))
            print("Lowest:", min(marks))

    except (FileNotFoundError, ValueError, KeyError):
        print("Student data is not available.")


def main():
    bot = ChatBot()
    bot.load_history()

    print("Welcome to", BOT_NAME)
    print("Type 'exit' to stop the chatbot.")

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            bot.save_history()
            break

        reply = bot.get_reply(user_input)
        print(BOT_NAME + ":", reply)

        bot.history.append({
            "user": user_input,
            "bot": reply
        })

    read_students()


if __name__ == "__main__":
    main()
