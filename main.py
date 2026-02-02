import os
import html2text
from gmail_utils import get_new_messages

OBSIDIAN_PATH = os.getenv("OBSIDIAN_PATH", os.path.expanduser("~/ObsidianMardown"))

CREDENTIALS_PATH = os.getenv("GMAIL_CREDENTIALS", os.path.join(os.path.dirname(__file__), "credentials.json"))
TOKEN_PATH = os.getenv("GMAIL_TOKEN", os.path.join(os.path.dirname(__file__), "token.json"))

def main():
    messages = get_new_messages(CREDENTIALS_PATH, TOKEN_PATH)
    if not messages:
        print("Нет новых писем")
        return

    for i, msg in enumerate(messages, 1):
        html_body = msg['html_body']
        markdown_body = html2text.html2text(html_body)

        filename = os.path.join(OBSIDIAN_PATH, f"{msg['id']}.md")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(markdown_body)

        print(f"Сохранили заметку: {filename}")

if __name__ == "__main__":
    main()
