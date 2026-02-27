import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def debug_openai():
    api_key = os.getenv('OPENAI_API_KEY')
    print(f"API Key start: {api_key[:5]}...")
    
    try:
        # Check if it's HF
        if api_key.startswith('hf_'):
            client = OpenAI(
                base_url="https://router.huggingface.co/v1",
                api_key=api_key
            )
        else:
            client = OpenAI(api_key=api_key)
            
        print("Client initialized successfully.")
        
        # Try a simple completion
        model = "meta-llama/Meta-Llama-3.1-8B-Instruct" if api_key.startswith('hf_') else "gpt-4o-mini"
        print(f"Using model: {model}")
        
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=5
        )
        print("Response received.")
        print(response.choices[0].message.content)
        
    except Exception as e:
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_openai()
