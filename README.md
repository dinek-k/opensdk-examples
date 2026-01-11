# OpenAI SDK Agents

This repository contains example agents and tools for building AI-powered workflows using the OpenAI SDK and SendGrid for email automation.

## Features

- Multiple agent personalities for sales outreach
- Tool integration for sending emails via SendGrid
- Example agent loops and tool calls
- Environment variable management with `.env`

## Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/your-repo.git
   cd OpenAI\ SDK
   ```

2. **Create and activate a Python virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   - Copy `.env.example` to `.env` and fill in your OpenAI and SendGrid API keys.
   - Example:
     ```
     OPENAI_API_KEY=your_openai_api_key
     SENDGRID_API_KEY=your_sendgrid_api_key
     ```

## Usage

Run any example script, e.g.:
```bash
uv run SalesOutreachAgent.py
```

## Files

- `SalesOutreachAgent.py`: Sales agent personalities and email sending tool
- `AgentLoop.py`: Example agent loop with tool calls
- `AgentAsTool.py`: Using agents as callable tools
- `.env`: Store your API keys (never commit real secrets to public repos!)

## License

MIT

## Disclaimer

**Do not commit your real API keys to public repositories.**  
Replace sensitive values in `.env` before sharing or publishing.
