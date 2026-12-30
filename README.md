# <img src="https://img.shields.io/badge/AI-MailPilot-blueviolet?style=for-the-badge" /> MailPilot

### AI-Powered Email & Task Management Assistant

Turn your inbox into an organized task list with the power of AI.

MailPilot is an intelligent email management assistant built using **Python, LangChain, and Google Gemini**. It integrates with Gmail to fetch emails, generate meaningful summaries, identify important information, and extract actionable tasks.

The goal is to reduce the time spent reading and organizing emails by transforming unstructured email content into useful, structured information.

---

## Features

- **Gmail Integration:** Authenticate with Gmail API and fetch recent emails.
- **Email Summarization:** Generate concise, easy-to-understand summaries using Google Gemini.
- **Email Cleaning:** Extract and clean email content by removing unnecessary HTML elements.
- **Task Extraction:** Identify actionable tasks from email content.
- **Priority Classification:** Categorize emails based on their importance.
- **Deadline Detection:** Identify deadlines and time-sensitive information mentioned in emails.
- **Smart Scheduling:** Planned integration with Google Calendar for task scheduling.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM integration and workflow development |
| Google Gemini | AI-powered email analysis |
| Gmail API | Fetching emails |
| BeautifulSoup | HTML parsing and email cleaning |
| Pydantic | Structured AI output |
| LangGraph | Planned agentic workflow development |
| Google Calendar API | Planned task scheduling |

---

##  How It Works

```text
        Gmail Account
             |
             v
       Gmail API
             |
             v
       Fetch Emails
             |
             v
      Extract Email Body
             |
             v
       Clean Email Data
             |
             v
      LangChain + Gemini
             |
             v
       AI Email Analysis
             |
       +-----+------+
       |            |
       v            v
    Summary     Task Extraction
       |            |
       v            v
  Importance    Deadline Detection
       |            |
       +------+-----+
              |
              v
       Task Management
              |
              v
     Google Calendar
       (Planned)
```

---

## Project Structure

```text
MailPilot/
│
├── main.py              # Main application entry point
├── credentials.json     # Gmail OAuth credentials (not committed)
├── token.json           # Gmail authentication token (not committed)
├── .env                 # API keys and environment variables
├── .gitignore           # Files excluded from Git
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

---

##  Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/MailPilot.git
cd MailPilot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Set up Gmail API credentials through Google Cloud Console and place your OAuth credentials file in the project directory.

### 5. Run the application

```bash
python main.py
```

---

## Security

The following files contain sensitive credentials and should never be pushed to GitHub:

```gitignore
.env
credentials.json
token.json
.venv/
__pycache__/
*.pyc
```

Never expose API keys or OAuth credentials publicly.

---

##  Project Roadmap

- [x] Gmail API authentication
- [x] Fetch recent emails
- [x] Extract email body content
- [x] Clean HTML email content
- [x] Integrate Google Gemini with LangChain
- [x] Generate AI-powered email summaries
- [ ] Implement structured output using Pydantic
- [ ] Extract actionable tasks and deadlines
- [ ] Classify emails by priority
- [ ] Develop intelligent workflows using LangGraph
- [ ] Integrate Google Calendar
- [ ] Automate task scheduling

---

## Objective

The objective of MailPilot is to explore the practical application of **Large Language Models (LLMs), LangChain, and Agentic AI** in everyday productivity.

By combining email understanding with intelligent task extraction and scheduling, MailPilot aims to transform a traditional inbox into a smart productivity assistant.

---

## Author

**Krishna Sadhwani**

Developed as a hands-on learning project to explore LangChain, LLM integration, and Agentic AI.

---

 If you find this project interesting, consider giving it a star!

*MailPilot — Your inbox, intelligently organized.*
