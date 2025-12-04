import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

print("Testing Gemini API with available models...")
print(f"API Key: {api_key[:10]}..." if api_key else "No API key found")

if api_key:
    genai.configure(api_key=api_key)
    
    # Try the models that are ACTUALLY available in your list
    models_to_try = [
        'gemini-2.0-flash',           # Available in your list
        'gemini-2.0-flash-001',       # Available in your list  
        'gemini-2.5-flash',           # Available in your list
        'gemini-pro-latest',          # Available in your list
        'gemini-flash-latest',        # Available in your list
        'gemini-2.0-flash-exp',       # Available in your list
        'models/gemini-2.0-flash',    # Full path
        'models/gemini-2.5-flash'     # Full path
    ]
    
    working_model = None
    
    for model_name in models_to_try:
        print(f"\nTrying model: {model_name}")
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content("Say 'Hello World' in one word.")
            print(f"✅ SUCCESS with {model_name}: {response.text}")
            working_model = model_name
            break
        except Exception as e:
            print(f"❌ Failed: {str(e)[:80]}...")
    
    if working_model:
        print(f"\n🎉 Working model found: {working_model}")
        print("\nTesting with a longer prompt...")
        try:
            model = genai.GenerativeModel(working_model)
            prompt = "Write a one-sentence professional greeting for a cover letter."
            response = model.generate_content(prompt)
            print(f"✅ Longer test: {response.text}")
        except Exception as e:
            print(f"❌ Longer test failed: {e}")
    else:
        print("\n❌ No working model found from the list.")
        
else:
    print("❌ Please add valid API key to .env file")