import os
import sys
from pathlib import Path


def escape_data(text: str) -> str:
    return text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def escape_property(text: str) -> str:
    return escape_data(text).replace(":", "%3A").replace(",", "%2C")


def report(problems: dict[Path, list[str]], title: str, warn: bool) -> int:
    """Print the problems found in each notebook and return the exit code.

    With warn, the exit code is always 0, and on GitHub Actions each notebook's
    problems become one warning annotation (GitHub shows at most 10 per step).
    """
    annotate = warn and os.environ.get("GITHUB_ACTIONS") == "true"
    for path, messages in problems.items():
        if not messages:
            continue
        if annotate:
            text = "\n".join(
                message.removeprefix(f"{path=!s}: ") for message in messages
            )
            print(
                f"::warning file={escape_property(str(path))},"
                f"title={escape_property(title)}::{escape_data(text)}"
            )
        else:
            print("\n".join(messages), file=sys.stdout if warn else sys.stderr)
    return 0 if warn or not any(problems.values()) else 1
