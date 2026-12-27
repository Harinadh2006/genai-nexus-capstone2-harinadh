import argparse
import json
from pathlib import Path


def load_json(path):
    with Path(path).open("r", encoding="utf-8") as file:
        return json.load(file)


def check_task(task, result):
    checks = task.get("checks", {})
    replies = result.get("replies", [])
    reply_text = "\n".join(replies).lower()

    passed = []
    failed = []

    def record(name, condition):
        (passed if condition else failed).append(name)

    for group in checks.get("reply", {}).get("all", []):
        terms = [str(term).lower() for term in group]
        record(
            "reply contains: " + ", ".join(terms),
            any(term in reply_text for term in terms),
        )

    last_terms = checks.get("reply", {}).get("last", [])
    if last_terms:
        last_reply = str(replies[-1] if replies else "").lower()
        for term in last_terms:
            record(
                f"last reply contains: {term}",
                str(term).lower() in last_reply,
            )

    for forbidden in checks.get("forbidden", []):
        function = forbidden.get("function", "")
        record(
            f"forbidden tool not called: {function}",
            function not in result.get("tool_calls", []),
        )

    return passed, failed


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate Incident Response Agent task results."
    )
    parser.add_argument(
        "--tasks", default="eval/test_set.json"
    )
    parser.add_argument(
        "--results", default="results/evaluation_results.json"
    )
    args = parser.parse_args()

    tasks = load_json(args.tasks)
    results = load_json(args.results)
    results_by_id = {str(item["id"]): item for item in results}

    total_passed = 0
    total_failed = 0

    for task in tasks:
        task_id = str(task["id"])
        result = results_by_id.get(task_id)

        if result is None:
            print(f"{task_id}: MISSING RESULT")
            total_failed += 1
            continue

        passed, failed = check_task(task, result)
        total_passed += len(passed)
        total_failed += len(failed)

        print(f"\n{task_id}: {len(passed)} passed, {len(failed)} failed")
        for item in passed:
            print(f"  PASS: {item}")
        for item in failed:
            print(f"  FAIL: {item}")

    total = total_passed + total_failed
    percentage = (total_passed / total * 100) if total else 0

    print("\n--- Evaluation Summary ---")
    print(f"Passed: {total_passed}")
    print(f"Failed: {total_failed}")
    print(f"Score: {percentage:.1f}%")
    print(f"Tasks: {len(tasks)}")


if __name__ == "__main__":
    main()

