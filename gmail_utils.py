from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from googleapiclient.errors import HttpError
import base64

def get_service(credentials_file, token_file, scopes=["https://www.googleapis.com/auth/gmail.readonly"]):
    creds = Credentials.from_authorized_user_file(token_file, scopes)
    return build("gmail", "v1", credentials=creds)

def get_new_messages(credentials_file, token_file, query='subject:"Расписание САППОРТ" is:unread'):
    service = get_service(credentials_file, token_file)
    try:
        results = service.users().messages().list(userId="me", q=query).execute()
        messages = results.get("messages", [])
        output = []

        for msg in messages:
            message = service.users().messages().get(userId="me", id=msg['id'], format='full').execute()
            parts = message['payload'].get('parts', [])
            body = ""
            for part in parts:
                if part.get('mimeType') == 'text/html':
                    body = base64.urlsafe_b64decode(part['body']['data']).decode()
                    break
                    
            if not body and 'body' in message['payload'] and 'data' in message['payload']['body']:
                body = base64.urlsafe_b64decode(message['payload']['body']['data']).decode()
            output.append({'id': msg['id'], 'html_body': body})
        return output

    except HttpError as error:
        print(f"An error occurred: {error}")
        return []
