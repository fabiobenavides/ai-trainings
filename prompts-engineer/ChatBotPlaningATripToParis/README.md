# Paris Trip Chatbot

This exercise uses Python and the OpenAI SDK with the Groq API to answer three questions about planning a trip to Paris. Each request to `openai/gpt-oss-20b` includes the conversation history, uses a temperature of `0.0`, and limits the response to 100 tokens.

## Run with PowerShell

If you do not have a local environment file yet, create one from this folder.

```powershell
Copy-Item .env.example .env
```

Add your Groq API key to `.env`.

```text
GROQ_API_KEY=your_api_key_here
```

Then run the chatbot with `uv`.

```powershell
uv run --env-file .env python main.py
```

The program prints the questions and answers in English. The `conversation` list contains one system message and three pairs of user questions and assistant responses.
