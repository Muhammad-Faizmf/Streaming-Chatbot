from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from chatbot import graph

app = FastAPI()

def generate(message: str):
    for msg, metadata in graph.stream(
        {
            "messages": [
                {
                    "role": "user",
                    "content": message
                }
            ]
        },
        stream_mode="messages",
    ):
        if msg.content:
            yield msg.content

@app.get("/chat")
def chat(message: str):

    return StreamingResponse(
        generate(message),
        media_type="text/plain"
    )