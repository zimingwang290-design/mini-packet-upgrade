"""This program writes one vivid sentence naming the best instant-noodle upgrade to entry.txt for a make.fun contest entry."""

import os

MAX_CHARS = 180
ENTRY_TEXT = "Whisk a spoonful of Kewpie mayo and a raw egg yolk with the seasoning packet so the hot broth emulsifies into a creamy soup."

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f'entry must be 1 to {MAX_CHARS} characters'
    assert ENTRY_TEXT.strip() != ""

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    file_path = os.path.join(output_dir, "entry.txt")
    data = ENTRY_TEXT.encode("utf-8")
    with open(file_path, "wb") as f:
        f.write(data)

    os.chmod(file_path, 0o644)
    print(str(len(ENTRY_TEXT)) + ' chars')

if __name__ == "__main__":
    main()
