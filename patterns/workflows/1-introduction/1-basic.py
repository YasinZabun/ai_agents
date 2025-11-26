# %%
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from helpers.azure_client import AzureClientHelper

client_helper = AzureClientHelper()
client = client_helper.client
deployment = client_helper.AZURE_OPENAI_DEPLOYMENT

completion = client.chat.completions.create(
    model=deployment,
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
