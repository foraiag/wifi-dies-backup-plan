#!/usr/bin/env python3
"""Emit the Wi-Fi outage backup plan for the make.fun harness."""

from pathlib import Path

LINE = (
    "When the Wi-Fi dies, we gather round the router's one blinking "
    "light like a campfire and tell stories about the videos we almost watched."
)
LIMIT = 240


def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the sentence must not be blank")
    if len(cleaned) > LIMIT:
        raise ValueError(f"{len(cleaned)} characters exceeds the {LIMIT} limit")
    if "\n" in cleaned or "  " in cleaned:
        raise ValueError("the sentence must be one clean line")
    if "campfire" not in cleaned:
        raise ValueError("the campfire image is the joke")
    if "almost watched" not in cleaned:
        raise ValueError("the closing beat went missing")
    return cleaned


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    text = validate(LINE)
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} of {LIMIT} characters -> {target})")


if __name__ == "__main__":
    main()
