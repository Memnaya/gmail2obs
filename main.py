import os
from gmail_utils import get_new_messages

OBSIDIAN_PATH = os.getenv("OBSIDIAN_PATH", "/data/obsidian")

CREDENTIALS_PATH = os.getenv("GMAIL_CREDENTIALS", "/app/credentials.json")
TOKEN_PATH = os.getenv("GMAIL_TOKEN", "/app/token.json")

def main():
    messages = get_new_messages(credentials_file=CREDENTIALS_PATH, token_file=TOKEN_PATH)
    if not messages:
        print("Нет новых писем")
        return

    for i, msg in enumerate(messages, 1):
        filename = os.path.join(OBSIDIAN_PATH, f"schedule_{i}.html")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(msg['html_body'])
        print(f"Сохранили {filename}")

if __name__ == "__main__":
    main()
