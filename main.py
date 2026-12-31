
import json
import csv
import os
from typing import List, Dict
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
BOT_NAME = os.getenv("BOT_NAME", "MyChatBot")


# Parent class
class BotBase:

    def get_reply(self, message: str) -> str:
        return "Sorry, I don't understand."


# Child class - Inheritance
class ChatBot(BotBase):

    def __init__(self) -> None:
        self.history: List[Dict[str, str]] = []

    # Chatbot responses
    def get_reply(self, message: str) -> str:
        message = message.lower()
        words = message.split()

        if "hello" in words or "hi" in words:
            return "Hello! Welcome!"

        elif "name" in words:
            return "My name is " + BOT_NAME

        elif "python" in words:
            return "Python is a popular programming language."

        elif "how are you" in message:
            return "I am fine. Thank you!"

        elif "bye" in words:
            return "Goodbye! Have a nice day!"

        else:
            return super().get_reply(message)

    # Save chat history using JSON
    def save_history(self) -> None:
        with open("chat_history.json", "w") as file:
            json.dump(self.history, file, indent=4)

        print("Chat history saved!")

    # Load previous chat history
    def load_history(self) -> None:
        try:
            with open("chat_history.json", "r") as file:
                self.history = json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            self.history = []


# Read student details from CSV
def read_students() -> None:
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


# Main function
def main() -> None:
    bot = ChatBot()
    bot.load_history()

    print("\nWelcome to", BOT_NAME)
    print("Type 'exit' to stop the chatbot.")

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() == "exit":
            bot.save_history()
            break

        if not user_input:
            print("Please enter a message.")
            continue

        reply = bot.get_reply(user_input)
        print(BOT_NAME + ":", reply)

        bot.history.append({
            "user": user_input,
            "bot": reply
        })

    read_students()


if __name__ == "__main__":
    main()
