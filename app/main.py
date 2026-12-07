import gradio as gr
import requests
from fastapi import FastAPI

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5-coder:1.5b"
SYSTEM_PROMPT = "You are a helpful coding assistant. Write clean, correct code and briefly explain it."


def generate_code(prompt: str):
    if not prompt:
        return "Please enter a prompt."
    data = {
        "model": MODEL_NAME,
        "system": SYSTEM_PROMPT,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.2, "num_predict": 1024},
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=data, timeout=600)
        response.raise_for_status()
        return response.json().get("response", "No response found.")
    except Exception as e:
        return f"An error occurred: {str(e)}"


gui = gr.Interface(
    fn=generate_code,
    inputs=gr.Textbox(lines=5, label="Your Request", placeholder="e.g. Write a Python function that checks if a number is prime"),
    outputs=gr.Code(label="Assistant Response", language="markdown"),
    title="Local AI Coding Assistant",
    description=f"Powered by {MODEL_NAME} running locally with Ollama.",
    examples=[
        ["Write a Python function that checks if a number is prime."],
        ["Write a SQL query to get the top 5 highest paid employees."],
    ],
)

app = FastAPI(title="Local AI Coding Assistant")
app = gr.mount_gradio_app(app, gui, path="/")
