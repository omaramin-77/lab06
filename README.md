# Local AI Coding Assistant

**Omar Amin Abdelrazek — 231000573**

A coding assistant that runs entirely on the local machine using Ollama, served through FastAPI with a Gradio interface.

- Model: `qwen2.5-coder:1.5b` (coding model from the Ollama library)

## Run

Requires **Python 3.11 or 3.12** (Gradio 4.28 needs NumPy 1.x, which has no prebuilt wheels for Python 3.13).

```powershell
ollama pull qwen2.5-coder:1.5b
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000

## Screenshot

![App screenshot](screenshot.png)
