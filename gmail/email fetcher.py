
import base64

from gmail.authentication import authenticate_gmail
from config.settings import MAX_EMAILS


def extract_email_body(payload):

    mime_type = payload.get("mimeType", "")

    # Direct plain text or HTML body
    if mime_type in ["text/plain", "text/html"]:

        data = payload.get("body", {}).get("data")

        if data:
            return base64.urlsafe_b64decode(
                data
            ).decode("utf-8", errors="replace")

        return ""

    # Handle multipart emails
    if "parts" in payload:

        plain_body = ""
        html_body = ""

        for part in payload["parts"]:

            extracted = extract_email_body(part)
            part_type = part.get("mimeType", "")

            if part_type == "text/plain":
                plain_body += extracted

            elif part_type == "text/html":
                html_body += extracted

            elif part_type.startswith("multipart/"):
                plain_body += extracted

        # Prefer plain text
        return plain_body if plain_body.strip() else html_body

    return ""


def fetch_emails():

    service = authenticate_gmail()

    results = service.users().messages().list(
        userId="me",
        maxResults=MAX_EMAILS
    ).execute()

    messages = results.get("messages", [])

    emails = []

    print("\nTotal Emails Fetched:", len(messages))

    for message in messages:

        email = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="full"
        ).execute()

        headers = email["payload"].get("headers", [])

        subject = next(
            (
                h["value"]
                for h in headers
                if h["name"].lower() == "subject"
            ),
            "No Subject"
        )

        sender = next(
            (
                h["value"]
                for h in headers
                if h["name"].lower() == "from"
            ),
            "Unknown"
        )

        body = extract_email_body(email["payload"])

        emails.append({
            "sender": sender,
            "subject": subject,
            "body": body
        })

    return emails
