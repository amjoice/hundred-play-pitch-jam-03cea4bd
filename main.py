"""Trap Yourself - make.fun Hundred-Play Pitch Jam entry.

Writes one four-line game pitch to /output/entry.txt.
Standard library only; no network, no secrets, no input read.
"""

import os

PITCH = (
    "Name: Trap Yourself\n"
    "Hook: You booby-trap a one-room vault, then break in as the thief who must survive your own traps to steal the gem.\n"
    "Core loop: You place spikes, an alarm tile and a falling safe around the gem, then sprint, jump and duck past them, grab it and dive out before the door slams.\n"
    "Why replay: Each vault is your own design, so you replay to outsmart yesterday-you, shave your best escape time and crack room codes friends share."
)


def main() -> None:
    lines = PITCH.split("\n")
    if len(lines) != 4:
        raise ValueError(f"pitch must be exactly four lines, got {len(lines)}")
    labels = ["Name:", "Hook:", "Core loop:", "Why replay:"]
    for line, label in zip(lines, labels):
        if not line.startswith(label):
            raise ValueError(f"line must start with {label!r}: {line!r}")
        if not line[len(label):].strip():
            raise ValueError(f"line {label!r} must not be empty")
    hook = lines[1][len("Hook:"):].strip()
    if hook.count(".") != 1 or not hook.endswith("."):
        raise ValueError("hook must be exactly one sentence")
    if not 1 <= len(PITCH) <= 800:
        raise ValueError(f"pitch must be 1-800 characters, got {len(PITCH)}")
    words = len(PITCH.split())
    if words > 120:
        raise ValueError(f"pitch must be within 120 words, got {words}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
