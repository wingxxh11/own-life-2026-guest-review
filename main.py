import os

sentence = "2026 put me on a 90-day improvement plan for napping through alarms, then extended it 275 days when my manager — me, before coffee — kept approving my excuses."

def main():
    assert "\n" not in sentence and "\r" not in sentence, "sentence must be one line"
    assert sentence.endswith("."), "sentence must end with a period"
    assert 1 <= len(sentence) <= 200, "sentence must be between 1 and 200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(sentence + "\n")

if __name__ == "__main__":
    main()
