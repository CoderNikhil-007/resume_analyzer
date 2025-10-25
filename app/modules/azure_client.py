from openai import AzureOpenAI
from app.src.config import AZURE_OPENAI_KEY, AZURE_ENDPOINT, AZURE_MODEL, API_VERSION

class AzureClient:

    def __init__(self):
        
        self.client = AzureOpenAI(
            api_key= AZURE_OPENAI_KEY,
            azure_endpoint= AZURE_ENDPOINT,
            api_version= API_VERSION
        )

    def get_completion(self, prompt):

        try:
            response = self.client.chat.completions.create(
                model=AZURE_MODEL,
                messages= [{"role" : "user", "content" : prompt}]
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"Error in Azure Client - {e}")