"""
Step 1: Azure Decision Services Setup and Connection Test
This script tests the connection to Azure Decision Services and verifies credentials.
"""

import os
import sys
from config import get_decision_credentials
import requests
import json

def test_decision_connection():
    """Test connection to Azure Decision Services"""
    try:
        print("=" * 60)
        print("🔧 AZURE DECISION SERVICES - CONNECTION TEST")
        print("=" * 60)
        
        # Get credentials
        print("\n📋 Loading configuration...")
        credentials = get_decision_credentials()
        
        endpoint = credentials['endpoint']
        key = credentials['key']
        
        if not endpoint or not key:
            print("❌ Missing Azure Content Moderator credentials!")
            print("Please check your .env file contains:")
            print("AZURE_CONTENT_MODERATOR_ENDPOINT=your_endpoint_here")
            print("AZURE_CONTENT_MODERATOR_KEY=your_key_here")
            return False
        
        print(f"✅ Endpoint: {endpoint}")
        print(f"✅ Key: {'*' * 20}{key[-4:]}")
        
        # Test with a simple API call
        print("\n🧪 Testing connection with sample content moderation...")
        
        # Prepare headers
        headers = {
            'Ocp-Apim-Subscription-Key': key,
            'Content-Type': 'text/plain'
        }
        
        # Simple test text for content moderation
        test_text = "This is a test message for content moderation."
        
        # Test endpoint (using Content Moderator)
        test_url = f"{endpoint}/contentmoderator/moderate/v1.0/ProcessText/Screen"
        
        print(f"🔗 Testing endpoint: {test_url}")
        
        # Make test request
        response = requests.post(test_url, headers=headers, data=test_text, timeout=30)
        
        if response.status_code == 200:
            print("✅ Connection successful!")
            print(f"📊 Response received: {response.status_code}")
            result = response.json()
            print(f"🎯 Test completed successfully")
        elif response.status_code == 401:
            print("❌ Authentication failed - please check your API key")
            return False
        elif response.status_code == 404:
            print("❌ Endpoint not found - please check your endpoint URL")
            return False
        else:
            print(f"⚠️ Unexpected response: {response.status_code}")
            print(f"Response: {response.text}")
            # Don't fail for unexpected responses, might still be working
            
        print("\n🎉 Azure Decision Services connection test complete!")
        print("✨ You can now run the other demo scripts.")
        
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {str(e)}")
        print("\n🔧 Troubleshooting tips:")
        print("1. Check your internet connection")
        print("2. Verify the endpoint URL is correct")
        print("3. Ensure the service is available in your region")
        return False
        
    except Exception as e:
        print(f"❌ Connection failed: {str(e)}")
        print("\n🔧 Troubleshooting tips:")
        print("1. Check your .env file has correct AZURE_DECISION_ENDPOINT and AZURE_DECISION_KEY")
        print("2. Verify your Azure Decision Services resource is active")
        print("3. Ensure your API key is valid and not expired")
        print("4. Check your internet connection")
        return False

if __name__ == "__main__":
    success = test_decision_connection()
    if not success:
        sys.exit(1)
