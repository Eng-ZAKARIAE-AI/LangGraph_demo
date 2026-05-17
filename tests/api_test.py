import os
from google import genai

def test_gemini_api_key():
    # Grab the key from the environment
    api_key = os.environ.get("GEMINI_API_KEY")
    print("🔄 Testing Gemini API key...")

    try:
        # Initialize client and test
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model='gemini-3-flash-preview',
            contents='Respond with only the word "Success!"',
        )
        print(f"\n✅ Success! Response: {response.text.strip()}")
        
    except Exception as e:
        print(f"\n❌ API Key test failed.\nError details: {e}")

if __name__ == "__main__":
    test_gemini_api_key()