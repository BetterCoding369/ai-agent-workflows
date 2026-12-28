# Quickstart Guide: Using Free Daily Token APIs

All three providers expose OpenAI-compatible chat completion endpoints, so you can swap them into existing scripts or agent tools by changing just `base_url`, `api_key`, and `model`.

## Environment Setup
Store keys in environment variables (never hardcode keys in source files):
```bash
export FREE_MODEL_API_KEY="your-provider-key"
export FREE_MODEL_BASE_URL="https://oneaiapikey.com/v1" # Check provider docs for exact base URL
```

## Python Example (OpenAI SDK)
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["FREE_MODEL_API_KEY"],
    base_url=os.environ["FREE_MODEL_BASE_URL"],
)

resp = client.chat.completions.create(
    model="YOUR_FREE_MODEL_ID",  # Copy exact free model ID from the provider's /models page
    messages=[
        {"role": "system", "content": "You are a concise technical assistant."},
        {"role": "user", "content": "Give me a 3-step checklist for testing a new API endpoint."},
    ],
)
print(resp.choices[0].message.content)
```

## Provider Links
- One AI API Key Free Models: https://oneaiapikey.com/models/free
- Inferway: https://inferway.ai
- Malibu Free Uncensored AI API: https://malibu.tech/uncensored/free-uncensored-ai-api/

## Good Practices
- Always lock your account to the free tier or set a hard spend cap before running automated loops.
- Keep private or regulated data out of third-party free hosted endpoints.
