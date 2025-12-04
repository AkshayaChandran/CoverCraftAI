import os
from dotenv import load_dotenv
import google.generativeai as genai

print("="*60)
print("DEBUGGING GEMINI API")
print("="*60)

# 1. Check .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
print(f"1. API Key from .env: {'✓ LOADED' if api_key else '✗ NOT LOADED'}")
if api_key:
    print(f"   Key length: {len(api_key)} chars")
    print(f"   Key preview: {api_key[:15]}...")
    print(f"   Is it placeholder? {'YES' if 'your_actual' in api_key else 'NO'}")

# 2. Try to configure
if api_key and 'your_actual' not in api_key:
    try:
        genai.configure(api_key=api_key)
        print("\n2. Gemini configuration: ✓ SUCCESS")
        
        # 3. Test the model
        model_name = 'gemini-2.0-flash'
        print(f"\n3. Testing model: {model_name}")
        
        try:
            model = genai.GenerativeModel(model_name)
            print(f"   Model creation: ✓ SUCCESS")
            
            # 4. Test generation
            print(f"\n4. Testing generation...")
            response = model.generate_content("Write one sentence: 'Test successful'")
            print(f"   Generation: ✓ SUCCESS")
            print(f"   Response: '{response.text}'")
            
            # 5. Test cover letter prompt
            print(f"\n5. Testing cover letter generation...")
            prompt = "Write a one-paragraph cover letter opening for a Software Engineer position at Google."
            response2 = model.generate_content(prompt)
            print(f"   Cover letter test: ✓ SUCCESS")
            print(f"   Response length: {len(response2.text)} chars")
            print(f"   Preview: '{response2.text[:100]}...'")
            
        except Exception as e:
            print(f"   Model/generation error: {e}")
            
    except Exception as e:
        print(f"\n2. Gemini configuration: ✗ FAILED - {e}")
else:
    print("\n2. Gemini configuration: ✗ SKIPPED (no valid API key)")
    
print("\n" + "="*60)
print("DEBUG COMPLETE")
print("="*60)