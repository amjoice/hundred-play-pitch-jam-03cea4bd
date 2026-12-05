"""Trap Yourself - make.fun Hundred-Play Pitch Jam entry.

Writes one four-line game pitch to /output/entry.txt.
Standard library only; no network, no secrets, no input read.
"""

import os

NAME = "Trap Yourself"
HOOK = (
    "You booby-trap a one-room vault, then break in as the thief "
    "who must survive your own traps to steal the gem."
)
CORE_LOOP = (
    "You place spikes, an alarm tile and a falling safe around the gem, "
    "then sprint, jump and duck past them, grab it and dive out before the door slams."
)
WHY_REPLAY = (
    "Each vault is your own design, so you replay to outsmart yesterday-you, "
    "shave your best escape time and crack room codes friends share."
)

LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def build_pitch() -> str:
    parts = (NAME, HOOK, CORE_LOOP, WHY_REPLAY)
    return "\n".join(f"{label} {part}" for label, part in zip(LABELS, parts))


def validate_pitch(pitch: str) -> None:
    lines = pitch.split("\n")
    if len(lines) != len(LABELS):
        raise ValueError(f"pitch must be exactly four lines, got {len(lines)}")
    for line, label in zip(lines, LABELS):
        if not line.startswith(label):
            raise ValueError(f"line must start with {label!r}: {line!r}")
        if not line[len(label):].strip():
            raise ValueError(f"line {label!r} must not be empty")
    hook = lines[1][len(LABELS[1]):].strip()
    if hook.count(".") != 1 or not hook.endswith("."):
        raise ValueError("hook must be exactly one sentence")
    if not 1 <= len(pitch) <= 800:
        raise ValueError(f"pitch must be 1-800 characters, got {len(pitch)}")
    words = len(pitch.split())
    if words > 120:
        raise ValueError(f"pitch must be within 120 words, got {words}")


def main() -> None:
    pitch = build_pitch()
    validate_pitch(pitch)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(pitch + "\n")


if __name__ == "__main__":
    main()
