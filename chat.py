
import argparse
import uuid

from agent.core import respond


def main():
    parser = argparse.ArgumentParser(
        description="Veldra Incident Response Agent"
    )
    parser.add_argument(
        "--user",
        required=True,
        help="Authenticated Veldra employee ID",
    )
    args = parser.parse_args()

    session_id = f"chat-{uuid.uuid4().hex[:12]}"

    print("\nVeldra Incident Response Agent")
    print("Type 'exit' or 'quit' to stop.\n")

    while True:
        try:
            message = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nSession ended.")
            break

        if message.lower() in {"exit", "quit"}:
            print("Session ended.")
            break

        if not message:
            continue

        try:
            answer = respond(session_id, args.user, message)
            print(f"\nAgent: {answer}\n")
        except Exception as exc:
            print(f"\nAgent error: {exc}\n")


if __name__ == "__main__":
    main()
