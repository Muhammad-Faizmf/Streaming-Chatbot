# Streaming Chatbot API (using FastAPI & LangGraph)

A stateful, streaming chatbot service built with **LangGraph** and **FastAPI**. The service takes user prompts, runs them through a LangGraph agent powered by the **Gemini 2.5 Flash** model, and streams the responses chunk-by-chunk back to the client using FastAPI's `StreamingResponse`.

---

## System Architecture

### 1. API Sequence Flow

The diagram below details the sequence of requests, starting from the client invoking the FastAPI endpoint to the model yielding streaming tokens back:

```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant API as FastAPI Server (chatbot_api.py)
    participant Graph as LangGraph Agent (chatbot.py)
    participant LLM as Gemini 2.5 Flash
    
    Client->>API: GET /chat?message={message}
    API->>Graph: graph.stream(messages)
    Graph->>LLM: llm.invoke(prompt)
    LLM-->>Graph: yield response chunk
    Graph-->>API: yield message token
    API-->>Client: StreamingResponse (text/plain chunks)
```

### 2. LangGraph State Machine

The internal graph logic of the chatbot represents a direct state sequence:

```mermaid
stateDiagram-v2
    [*] --> chatbot: START (Pass message history)
    chatbot --> [*]: END (Return response to API stream)
```

---

## Setup & Configuration

### Prerequisites
Make sure you have Python 3.9+ installed and run the following commands to install dependencies:
```bash
pip install fastapi uvicorn langchain langgraph python-dotenv typing-extensions requests
```

### Environment Configuration
Create a `.env` file in the project folder (`/Users/faizan/AI/chatbot/.env`) and add your Gemini API key:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

---

## Usage

### 1. Run the FastAPI Server
Start the Uvicorn development server:
```bash
uvicorn chatbot_api:app --reload --port 6000
```
Outputs:
```text
INFO:     Started server process [6208]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:6000 (Press CTRL+C to quit)
```

### 2. Send Chat Messages
Open your browser or make a GET request using `curl` to stream a chat response:
```bash
curl "http://127.0.0.1:6000/chat?message=hello%20there"
```
The endpoint will return a chunked, real-time plain text stream of tokens.
