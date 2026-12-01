"""Housecat apology: sincerely not sorry about the coffee."""
import os, sys
ENTRY = "I'm sorry your keyboard drank your coffee; it was warm, it clicked when I stepped on it, and honestly it asked for seconds."
MAX_LEN = 200
SCENE_WORDS = ("coffee", "keyboard")
OUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")

def says_something(line):
    return bool(line.strip())

def short_enough(line):
    return len(line) <= MAX_LEN

def tidy_text(line):
    return "\n" not in line and all(ord(c) >= 32 for c in line)

def final_stop(line):
    return line.endswith(".")

def apology_present(line):
    return "sorry" in line.lower()

def cat_attitude(line):
    low = line.lower(); return all(w in low for w in SCENE_WORDS) and "warm" in low

def punchline_last(line):
    return line.lower().endswith("seconds.")

RULES = [("silent", says_something), ("too_long", short_enough), ("untidy", tidy_text), ("no_stop", final_stop), ("no_apology", apology_present), ("no_attitude", cat_attitude), ("flat_ending", punchline_last)]

def check_entry(line):
    for label, guard in RULES:
        if not guard(line):
            print(f"rejected: {label}", file=sys.stderr); raise SystemExit(1)

def write_output():
    os.makedirs(os.path.dirname(OUT_PATH) or ".", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh: fh.write(ENTRY + "\n")

def verify_output():
    with open(OUT_PATH, "rb") as fh: got = fh.read()
    if got != (ENTRY + "\n").encode("utf-8"): print("rejected: mismatch", file=sys.stderr); raise SystemExit(1)

def main(): check_entry(ENTRY); write_output(); verify_output()
if __name__ == "__main__": main()
