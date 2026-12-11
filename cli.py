"""Terminal chat interface. Run with:  python cli.py"""

import sys

from openai import OpenAIError

from chatbot import FAQChatbot


def main() -> None:
    try:
        bot = FAQChatbot()
    except OpenAIError:
        sys.exit("OpenAI API key not found. Copy .env.example to .env and add your key.")
    except (OSError, ValueError) as e:
        sys.exit(f"Could not load the FAQ file: {e}")

    print(f"Welcome to {bot.business_name}! Ask a question, or type 'quit' to exit.\n")
    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if question.lower() in {"quit", "exit"}:
            break
        if not question:
            continue
        try:
            print(f"Bot: {bot.ask(question)}\n")
        except OpenAIError as e:
            print(f"Bot: Sorry, something went wrong ({type(e).__name__}: {e}). Please try again.\n")

    print("Goodbye!")


if __name__ == "__main__":
    main()
