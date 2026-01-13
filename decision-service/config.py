# Configuration for Azure AI Decision Services
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class DecisionConfig:
    def __init__(self):
        # Azure AI Decision Service endpoints and keys
        self.content_moderator_endpoint = os.getenv('AZURE_CONTENT_MODERATOR_ENDPOINT')
        self.content_moderator_key = os.getenv('AZURE_CONTENT_MODERATOR_KEY')
        self.debug = os.getenv('DEBUG', 'False').lower() == 'true'
    
    def get_content_moderator_credentials(self):
        """Returns content moderator credentials"""
        return {
            'endpoint': self.content_moderator_endpoint,
            'key': self.content_moderator_key
        }
    
    def is_debug_enabled(self):
        """Returns debug mode status"""
        return self.debug

# Create a global config instance
config = DecisionConfig()

def get_decision_credentials():
    """Returns content moderator credentials for decision making"""
    return config.get_content_moderator_credentials()
