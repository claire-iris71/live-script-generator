# Live Streaming Script Generator
A web tool built with Flask + DeepSeek API for generating live-stream scripts, supporting streaming Markdown output.

## Features
- Customizable product, target audience, duration and additional requirements
- Multiple prompt templates, with support for saving custom templates
- Real-time streaming script output; preview / Markdown source code / in-place editing
- Copy, export as Markdown, export as PDF and print
- Local browser storage for history records
- API Key managed via backend environment variables; secret keys are never exposed to the frontend

## Tech Stack
- Python + Flask
- DeepSeek API (OpenAI-compatible interface)
- Native HTML / JavaScript, Marked for rendering
- python-dotenv for environment variable management

## Run
1. Clone the project
2. Create a virtual environment and install dependencies
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
