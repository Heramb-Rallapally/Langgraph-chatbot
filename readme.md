# Streamlit Chatbot with LangGraph & Persistent History

An AI-powered chatbot application built with **Streamlit**, **LangGraph**, and **Google Gemini API** that maintains conversation history across multiple chat threads.

## Features

- 🤖 Real-time AI responses powered by Google Gemini 2.5 Flash
- 💾 Persistent conversation history using SQLite
- 🔄 Multi-threaded chat management
- ⚡ Streaming message responses
- 📜 Load and switch between previous conversations

## Project Structure

```
langgraph/chatbot/
├── resume_frontend.py    # Streamlit UI & chat interface
├── backend.py            # LangGraph workflow & database logic
├── chatbot.db            # SQLite database (auto-generated)
└── .env                  # Environment variables
```

## Installation

1. Install dependencies:
   ```bash
   pip install streamlit langchain langchain-google-genai langgraph
   ```

2. Create a `.env` file with your Google API key:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```

## Usage

Run the Streamlit app:
```bash
streamlit run resume_frontend.py
```

## How It Works

- **Backend**: LangGraph creates a state graph with a chat node that invokes the Gemini LLM
- **Frontend**: Streamlit renders the UI with sidebar navigation for thread management
- **State Management**: SQLite checkpointer persists messages across sessions
