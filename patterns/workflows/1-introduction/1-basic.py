# %%
import os
# The line `from openai import AzureOpenAI` is importing the `AzureOpenAI` class from the `openai`
# module. This class likely contains the necessary methods and functionalities to interact with the
# Azure OpenAI service, such as creating completions for chat conversations as shown in the code
# snippet.
from openai import AzureOpenAI

# --- Azure Configuration ---
# 1. Set these environment variables or replace the os.getenv() calls directly
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT") # Your Azure endpoint (e.g., "https://your-resource-name.openai.azure.com/")
AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")           # Your Azure API key
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT") # Your *deployment name* in Azure
API_VERSION = "2025-01-01-preview" # Or any version your deployment supports

# 2. Initialize the AzureOpenAI client
client = AzureOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_KEY,
    api_version=API_VERSION,
)

# 3. Use your deployment name for the 'model' parameter
completion = client.chat.completions.create(
    model=AZURE_OPENAI_DEPLOYMENT, # <-- This must be your deployment name
    messages=[
        {"role": "system", "content": "You're a helpful assistant."},
        {
            "role": "user",
            "content": "Write a limerick about the Python programming language.",
        },
    ],
)

response = completion.choices[0].message.content
print(response)
# %%
