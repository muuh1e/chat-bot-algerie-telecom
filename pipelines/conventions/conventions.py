# pipelines/offers/offers.py
from deepseek_client import call_deepseek
import json

SYSTEM_PROMPT = """
You are an expert in Company conventions. 
Analyze the input JSON and provide a structured summary of the requested conve.
"""

def run_conventions_pipeline(input_json: dict):
    # 1. Convert the input dict to a string to pass to the LLM
    user_content_str = json.dumps(input_json, indent=2, ensure_ascii=False)
    
    # 2. Add any specific logic here (e.g., if you need to fetch extra data from a file)
    # ...
    
    # 3. Call DeepSeek
    print("--- Pipeline: Running Offers ---")
    response_text = call_deepseek(SYSTEM_PROMPT, user_content_str)
    
    return response_text