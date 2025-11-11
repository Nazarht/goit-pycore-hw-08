import readline
import traceback

from app.utils import parse_input
from app.handlers import handlers
from app.memory import load_data, save_data


def main():
    contacts = load_data()

    while True:
        try:
            user_input = input("Enter a command: ")
        except (EOFError, KeyboardInterrupt):
            print("\nGood bye!")
            break

        if not user_input.strip():
            continue

        command, args = parse_input(user_input)
        command = command.lower()

        if command in ("exit", "close"):
            print("Good bye!")
            save_data(contacts)
            break

        handler = handlers.get(command, None)
        if handler is None:
            print("Invalid command")
            continue

        result = handler(args, contacts)
        print(result)


if __name__ == "__main__":
    main()
