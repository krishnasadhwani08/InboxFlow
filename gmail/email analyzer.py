
from typing import Optional, Literal

from pydantic import BaseModel, Field

from langchain_google_genai import ChatGoogleGenerativeAI

from ai.prompts import email_prompt


# Define structured output
class EmailAnalysis(BaseModel):

    summary: str = Field(
        description="Short and accurate email summary"
    )

    email_type: Literal[
        "opportunity",
        "promotional",
        "personal",
        "transactional",
        "other"
    ]

    priority: Literal[
        "low",
        "medium",
        "high"
    ]

    action_required: bool

    task: Optional[str] = None

    deadline: Optional[str] = None


# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0
)

# Enable structured output
structured_llm = llm.with_structured_output(
    EmailAnalysis
)

# Create LangChain pipeline
analysis_chain = email_prompt | structured_llm


def analyze_email(sender, subject, email_body):

    response = analysis_chain.invoke({

        "sender": sender,
        "subject": subject,
        "email_body": email_body

    })

    return response
