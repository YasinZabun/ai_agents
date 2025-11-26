import os
from openai import AzureOpenAI

class AzureClientHelper:
    """Helper class to manage Azure OpenAI client initialization."""
    
    def __init__(self):
        self.AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
        self.AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")
        self.AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
        self.API_VERSION = "2025-01-01-preview"
        self.client = self._initialize_client()
        self.client_async = self._initialize_client_async()
    
    def _initialize_client(self):
        """Initialize and return an AzureOpenAI client."""
        client = AzureOpenAI(
            azure_endpoint=self.AZURE_OPENAI_ENDPOINT,
            api_key=self.AZURE_OPENAI_KEY,
            api_version=self.API_VERSION,
        )
        return client
    
    def _initialize_client_async(self):
        """Initialize and return an AsyncAzureOpenAI client."""
        from openai import AsyncAzureOpenAI
        client = AsyncAzureOpenAI(
            azure_endpoint=self.AZURE_OPENAI_ENDPOINT,
            api_key=self.AZURE_OPENAI_KEY,
            api_version=self.API_VERSION,
        )
        return client