# ChatGPT Conversation Extractor

A web application built with Flask that extracts conversations from public ChatGPT Share URLs and presents them in a clean, readable format.

The idea behind this project was simple: when I wanted to save or review ChatGPT conversations, copying and cleaning the content manually was time-consuming. This project automates that process by fetching a shared conversation, extracting its messages, and displaying them with proper Markdown formatting.

---

## Features

- Extract conversations from public ChatGPT Share URLs
- Preserve the original message order
- Render Markdown correctly
- Display code blocks, tables, and lists
- Copy individual messages or the entire conversation
- Responsive interface for desktop and mobile
- Clean and readable conversation layout

---

## Technologies Used

- Python
- Flask
- Playwright
- BeautifulSoup4
- Markdown
- HTML
- CSS

---

## Project Structure

```
chatgpt-conversation-extractor/
│
├── app.py
├── requirements.txt
├── extractor/
│   ├── browser.py
│   ├── chatpeek_engine.py
│   ├── conversation_extractor.py
│   ├── formatter.py
│   └── ...
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/karthikchilukuri917-cpu/chatgpt-conversation-extractor.git

cd chatgpt-conversation-extractor
```

Install the dependencies

```bash
pip install -r requirements.txt
```

Install Playwright browsers

```bash
playwright install
```

Run the application

```bash
python app.py
```

Open your browser and visit

```
http://127.0.0.1:5000
```

---

## How to Use

1. Open ChatGPT.
2. Create a public Share Link for your conversation.
3. Copy the Share URL.
4. Paste it into the application.
5. Click **Extract**.
6. Browse or copy the extracted conversation.

---

## Screenshots

### Home Page

*(Add screenshot here)*

### Extracted Conversation

*(Add screenshot here)*

---

## Current Capabilities

- Supports public ChatGPT Share URLs
- Extracts complete conversations
- Preserves conversation flow
- Renders Markdown content
- Displays code blocks and tables
- Supports copying extracted conversations

---

## Roadmap

Future improvements planned for this project include:

- Syntax highlighting for code blocks
- PDF export
- DOCX export
- Download conversation as Markdown
- Better image handling
- Search within conversations
- Dark/Light theme switch
- Improved conversation UI

---

## Why I Built This

I built this project to better understand how modern web applications load and structure data, especially React-based applications. It was also an opportunity to explore browser automation, HTML parsing, and Markdown rendering while creating a tool that solves a real problem.

The project is still evolving, and additional features will continue to be added over time.

---

## License

This project is licensed under the MIT License.