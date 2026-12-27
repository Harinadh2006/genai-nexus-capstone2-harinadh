
import json
import sys
import traceback
from pathlib import Path

from agent.core import respond


def run_tasks(input_path: str, output_path: str) -> None:
    input_file = Path(input_path)
    output_file = Path(output_path)

    with input_file.open("r", encoding="utf-8") as file:
        tasks = json.load(file)

    results = []

    for task in tasks:
        task_id = str(task["id"])
        replies = []

        for index, message in enumerate(task["messages"]):
            user = str(message["user"])
            text = str(message["text"])

            # Keep the same session for all messages in one task.
            session_id = f"evaluation-{task_id}"

            try:
                reply = respond(session_id, user, text)
                replies.append(str(reply or ""))
            
            except Exception as exc:
                print(
                    f"Task {task_id}, message {index + 1} failed:",
                    file=sys.stderr,
                    flush=True,
                )
                traceback.print_exception(
                    type(exc),
                    exc,
                    exc.__traceback__,
                    file=sys.stderr,
                )
                replies.append(
                    "I could not complete this request due to an internal error."
                )

        results.append({
            "id": task_id,
            "replies": replies,
        })

    output_file.parent.mkdir(parents=True, exist_ok=True)

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(
            "Usage: python run_tasks.py <input_tasks.json> <output_results.json>",
            file=sys.stderr,
        )
        sys.exit(2)

    run_tasks(sys.argv[1], sys.argv[2])
