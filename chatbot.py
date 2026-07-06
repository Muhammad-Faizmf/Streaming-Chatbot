from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langgraph.graph import StateGraph, START, END, MessagesState
from langchain_core.messages import SystemMessage
from dotenv import load_dotenv
import os

load_dotenv()

llm = init_chat_model(
    "gemini-2.5-flash",
    model_provider="google_genai",
    api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0,
    streaming=True  # for user api, use this for streaming
)

SYSTEM_PROMPT = """
You are a helpful AI assistant.

Rules:
- Respond in plain text only.
- Do not use Markdown.
- Be concise.
- If you don't know something, say so.
"""

def chatbot(state: MessagesState):
    response = llm.invoke([
        SystemMessage(content=SYSTEM_PROMPT),
    ] + state["messages"])

    return {
        "messages": response
    }

builder = StateGraph(MessagesState)
builder.add_node("chatbot", chatbot)
builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)

graph = builder.compile()