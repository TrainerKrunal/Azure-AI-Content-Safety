"""
Step 2: Azure Content Moderator Demo
This script demonstrates content moderation capabilities for decision making.
"""

import os
import sys
from config import get_decision_credentials
import requests
import json

def moderate_text_content():
    """Demonstrate text content moderation"""
    try:
        print("=" * 60)
        print("🛡️ AZURE CONTENT MODERATOR - TEXT ANALYSIS")
        print("=" * 60)
        
        # Get credentials
        credentials = get_decision_credentials()
        endpoint = credentials['endpoint']
        key = credentials['key']
        
        # Sample texts to moderate
        test_texts = [
            "Hello! This is a friendly message about our new product launch.",
            "This content contains some potentially inappropriate language that might need review.",
            "Contact us at help@company.com or call 555-123-4567 for support.",
            "Visit our website at https://example.com for more information."
        ]
        
        print(f"\n🔍 Analyzing {len(test_texts)} text samples...")
        
        headers = {
            'Ocp-Apim-Subscription-Key': key,
            'Content-Type': 'text/plain'
        }
        
        for i, text in enumerate(test_texts, 1):
            print(f"\n--- Sample {i} ---")
            print(f"Text: {text}")
            
            # Content moderation endpoint
            url = f"{endpoint}/contentmoderator/moderate/v1.0/ProcessText/Screen"
            
            # Parameters for different types of analysis
            params = {
                'language': 'eng',
                'autocorrect': 'true',
                'PII': 'true',
                'classify': 'true'
            }
            
            response = requests.post(url, headers=headers, data=text, params=params)
            
            if response.status_code == 200:
                result = response.json()
                
                # Display results
                print("✅ Moderation Results:")
                
                # Terms analysis
                if 'Terms' in result and result['Terms']:
                    print(f"🚨 Flagged Terms: {len(result['Terms'])} found")
                    for term in result['Terms'][:3]:  # Show first 3
                        print(f"   - '{term['Term']}' (Index: {term['Index']})")
                else:
                    print("✅ No inappropriate terms found")
                
                # Classification
                if 'Classification' in result:
                    classification = result['Classification']
                    print(f"📊 Content Classification:")
                    
                    categories = ['Category1', 'Category2', 'Category3']
                    for category in categories:
                        if category in classification:
                            score = classification[category]['Score']
                            print(f"   - {category}: {score:.3f}")
                
                # PII detection
                if 'PII' in result and result['PII']:
                    print(f"🔒 PII Detected:")
                    pii_items = result['PII']
                    for pii in pii_items:
                        if isinstance(pii, dict) and 'Detected' in pii:
                            print(f"   - {pii['Detected']} at index {pii.get('Index', 'N/A')}")
                else:
                    print("✅ No PII detected")
                    
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
        
        print(f"\n🎯 Content Moderation Analysis Complete!")
        print("📊 Use these insights for:")
        print("   • Automated content filtering")
        print("   • Risk assessment and compliance")
        print("   • User-generated content management")
        print("   • Brand safety and reputation protection")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during content moderation: {str(e)}")
        return False

def demonstrate_decision_workflow():
    """Show how content moderation supports decision making"""
    print("\n" + "=" * 60)
    print("🎯 DECISION WORKFLOW DEMONSTRATION")
    print("=" * 60)
    
    print("\n📋 Content Moderation Decision Framework:")
    print("1. 🔍 Automatic content scanning")
    print("2. 📊 Risk score calculation") 
    print("3. 🚨 Flag high-risk content")
    print("4. ✅ Auto-approve safe content")
    print("5. 👥 Human review for borderline cases")
    
    print("\n💼 Business Applications:")
    print("• Social media platforms")
    print("• E-commerce product reviews")
    print("• Customer support tickets")
    print("• User forum moderation")
    print("• Educational content filtering")

if __name__ == "__main__":
    print("🚀 Starting Azure Content Moderator Demo")
    
    success = moderate_text_content()
    
    if success:
        demonstrate_decision_workflow()
        print("\n✨ Demo completed successfully!")
    else:
        print("\n❌ Demo failed")
        sys.exit(1)
