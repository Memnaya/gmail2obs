from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
import base64

def get_service(credentials_file="credentials.json", token_file="token.json"):
    creds = Credentials.from_authorized_user_file(
        token_file,
        ["https://www.googleapis.com/auth/gmail.readonly"]
    )
    return build("gmail", "v1", credentials=creds)

def get_new_messages(query="subject:Расписание is:unread", credentials_file="credentials.json", token_file="token.json"):
    service = get_service(credentials_file, token_file)
    results = service.users().messages().list(userId="me", q=query).execute()
    msgs = []
    for m in results.get("messages", []):
        msg_data = service.users().messages().get(userId="me", id=m["id"], format="full").execute()
        for part in msg_data["payload"].get("parts", []):
            if part["mimeType"] == "text/html":
                data = base64.urlsafe_b64decode(part["body"]["data"]).decode("utf-8")
                msgs.append({
                    "html_body": data,
                    "id": m["id"]
                })
    return msgs
