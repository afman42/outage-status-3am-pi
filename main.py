import os

ENTRY_TEXT = "It's 3 A.M., production is down, and this status page is awake so you don't have to be: engineers are on it, coffee is doing triage."

def validate(text):
    if (
        not 1 <= len(text) <= 140
        or text != text.strip()
        or len(text.splitlines()) != 1
        or any(char in text for char in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029")
        or not text.endswith(".")
        or "3 A.M." not in text
        or "production is down" not in text
    ):
        raise ValueError("Expected a single line of 1..140 characters without leading or trailing whitespace, ending with a period and mentioning 3 A.M. and production is down")


assert 1 <= len(ENTRY_TEXT) <= 140
validate(ENTRY_TEXT)
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
    output_file.write(ENTRY_TEXT)
