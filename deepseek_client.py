# deepseek_client.py
import requests
import os

# Update this with your NEW key after rotating it
API_KEY = "hl19FXcq7Aw0POD9SzqNFvTmh7U4WPSq_YV1qx_ADGi4Z82UYU-MMGzUCGQx1jX3S7z82grSpFHzVbWyAppr3w"
API_URL = "https://api.modelarts-maas.com/v2/chat/completions"

def call_deepseek(system_prompt: str, user_content: str):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    
    payload = {
        "model": "deepseek-v3.1",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content}
        ],
        "stream": False
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=30)
        
        # This prints the raw response text if the status code is bad
        if not response.ok:
            print(f"API Error Response: {response.text}")
            
        response.raise_for_status() 
        
        result = response.json()
        return result['choices'][0]['message']['content']
        
    except Exception as e:
        # --- CHANGE: Print the full error and RETURN it so we can see it ---
        error_msg = f"DEBUG ERROR: {str(e)}"
        if 'response' in locals() and hasattr(response, 'text'):
             error_msg += f" | Server said: {response.text}"
        
        print(error_msg)
        return error_msg