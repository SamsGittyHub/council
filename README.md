# Council — Multi-AI Counsel Orchestration

Small Python project that runs multiple LLMs in parallel and fuses their answers.

Quickstart

1. Create a Python 3.10+ virtual environment and activate it:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file (copy from `.env.example`) and set API keys:

```bash
cp .env.example .env
# edit .env and fill keys
```

4. Run the application:

```bash
python main.py
```

Files to know
- `main.py`: CLI entrypoint that uses `AICounselSystem`.
- `counselor.py`: Core orchestration logic for contacting models and fusing answers.
- `config.json`: Defines models, roles and provider endpoints.

Notes
- The project expects environment variables for API keys (see `.env.example`).
- The `openai` Python package is used to talk to model endpoints; make sure you have compatible package version.

If you want, I can attempt to create a virtualenv and install dependencies now.
# council
