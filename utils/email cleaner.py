
import re
from bs4 import BeautifulSoup


def clean_email_body(body):

    soup = BeautifulSoup(body, "html.parser")

    # Remove unnecessary HTML elements
    for tag in soup([
        "script",
        "style",
        "head",
        "meta",
        "link"
    ]):
        tag.decompose()

    text = soup.get_text(separator=" ")

    # Remove URLs
    text = re.sub(
        r"https?://\S+|www\.\S+",
        "",
        text,
        flags=re.IGNORECASE
    )

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    text = text.replace("\xa0", " ")

    return text.strip()
